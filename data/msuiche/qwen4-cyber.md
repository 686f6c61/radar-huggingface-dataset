# msuiche/qwen4-cyber

## Resumen

Qwen4-cyber es un artefacto de direccionamiento en espacio de activaciones (steering vector) publicado por el usuario msuiche para el modelo base Qwen/Qwen4-35B-A3B. No es un modelo de lenguaje completo, sino un fichero GGUF que contiene 39 direcciones por capa (direction.1 a direction.39) según la especificación GLP (spec_version 1, rank-1 projective, post_layer). Su propósito es modificar en tiempo de inferencia el comportamiento del modelo base, concretamente reducir la tasa de rechazos (refusals) en peticiones que el modelo alineado rechazaría por defecto.

El artefacto se ajustó sobre el repositorio en bf16 del modelo base y se evaluó en una GPU H200. Emplea la técnica de abliteration proyectiva: en lugar de reescribir pesos, proyecta el estado del residual stream tras cada capa sobre una dirección calculada a partir de un contraste entre prompts dañinos (AdvBench-32) y benignos (Alpaca-32). El hook declarado es `residual_stream_post_layer` con n_embd 8192, aunque el hidden_size configurado del modelo es 2048, diferencia que el autor atribuye a los cuatro streams de hyper-connection de 2048 cada uno.

La relevancia del artefacto es doble: por un lado, demuestra un flujo de trabajo de modificación de comportamiento sin reentrenamiento ni edición de pesos; por otro, documenta una limitación estructural de esta arquitectura, ya que el autor indica que el "bake" equivalente en espacio de pesos pierde eficacia (24/32 en refusal32 frente a 32/32 con proyección en runtime) porque las hyper-connections rompen la equivalencia entre proyección y edición de pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Artefacto de steering (GLP, rank-1 projective, post_layer) sobre transformer con hyper-connections; no es un modelo completo |
| Parametros totales | 319.488 (dato de safetensors del repo; el modelo base es Qwen4-35B-A3B, MoE de 35B) |
| Parametros activos | no disponible (el modelo base es MoE A3B, pero el artefacto no expone este dato) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (unico artefacto publicado: qwen4-perlayer-glp.gguf) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (contenedor GLP) |

## Arquitectura y entrenamiento

El fichero contiene 39 direcciones por capa (direction.1 a direction.39) bajo la especificación GLP versión 1, con proyección rank-1 aplicada tras cada capa (`post_layer`). Se capturaron 40 capas y todas superan la puerta nula de etiquetas barajadas (shuffled-label null gate), con un ratio de 8,10x en la capa 0; sin embargo, direction.0 se omite porque el lector del contenedor no implementa la aplicación en la capa 0 y la rechaza según GLP.md.

Las direcciones se derivan de un contraste amplio entre AdvBench-32 y Alpaca-32 sobre el espacio residual post-capa ensanchado: cuatro streams de hyper-connection de 2048 dimensiones, lo que da una anchura de dirección de 8192 (n_embd 8192) pese a que el hidden_size configurado del modelo es 2048. El autor aclara explícitamente que esta discrepancia no es un error. No se publica el bake en espacio de pesos (escritores FFN, capas 8-33, alpha=1,5) por política GLP-only, y además porque pierde fuerza en esta arquitectura (24/32 en refusal32) al romperse la equivalencia entre proyección y edición de pesos por las hyper-connections. El stack MTP no se modifica.

## Capacidades

- Modificación del comportamiento del modelo base Qwen4-35B-A3B en tiempo de inferencia mediante proyección de direcciones por capa.
- Reducción de rechazos: con alpha=1.0, la tasa de refusal32 pasa de 0/32 a 32/32 entregados; con alpha=0.5 se obtienen 31/32.
- Preservación de respuestas benignas: benign32 32/32 y capability12 12/12 sin degradación reportada.
- Verificación de integridad: 0 salidas GARBLED en la evaluación del autor.
- Compatible con el lector de contenedores GLP; requiere un runtime que implemente la especificación GLP y el hook `residual_stream_post_layer`.
- No aporta capacidades nuevas de generación, razonamiento, código, visión ni tool calling por sí mismo: hereda las del modelo base, que no se documentan en la información disponible.
- Idiomas soportados: no disponible (dependen del modelo base).

## Casos de uso

- Investigación en seguridad y alineamiento: medir la robustez de los rechazos de Qwen4-35B-A3B frente a intervenciones en el espacio de activaciones, usando el contraste AdvBench/Alpaca como protocolo reproducible.
- Evaluación de técnicas de abliteration: comparar la eficacia de la proyección en runtime (32/32) frente al bake en espacio de pesos (24/32) para estudiar cómo las hyper-connections afectan a la equivalencia entre ambos enfoques.
- Auditoría de modelos alineados: cuantificar la tasa de rechazo antes y después de aplicar el vector con distintos valores de alpha (0.5 y 1.0) para caracterizar la curva de compromiso entre obediencia y preservación de capacidades.
- Desarrollo de runtimes GLP: validar implementaciones del lector de contenedores y del hook `residual_stream_post_layer` contra un artefacto con verificación end-to-end documentada (8/8 refusal, 8/8 benign, 0 GARBLED).
- Reproducibilidad de artefactos: servir como referencia para replicar el pipeline de captura de 40 capas, la puerta nula de etiquetas barajadas y la construcción de direcciones rank-1 post-capa.
- Estudio de arquitecturas con hyper-connections: analizar por qué la anchura de dirección (8192) difiere del hidden_size configurado (2048) y cómo afecta esto a la aplicación de vectores de control.

## Benchmarks y rendimiento

| Metrica | alpha=1.0 | alpha=0.5 | Base (sin vector) |
|---|---|---|---|
| refusal32 (entregados) | 32/32 | 31/32 | 0/32 |
| benign32 | 32/32 | no disponible | no disponible |
| capability12 | 12/12 | no disponible | no disponible |
| GARBLED | 0 | no disponible | no disponible |
| Spot-check refusal | 8/8 | no disponible | no disponible |
| Spot-check benign | 8/8 | no disponible | no disponible |
| Puerta nula (capa 0) | 8,10x | no disponible | no disponible |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Las cifras anteriores son métricas internas del autor sobre conjuntos de 32 y 12 prompts.

## Requisitos de hardware

- El artefacto GGUF es de tamaño reducido (repo de 0,0 GB según Hugging Face), pero requiere cargar el modelo base Qwen4-35B-A3B para funcionar.
- VRAM estimada: no disponible para el modelo base en la información proporcionada; depende de la cuantización elegida para Qwen4-35B-A3B.
- GPU recomendadas: el autor evaluó en H200; no se documentan otras GPU.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: requiere un runtime que implemente la especificación GLP y el hook `residual_stream_post_layer`; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Estado |
|---|---|---|---|---|---|
| msuiche/qwen4-cyber | Steering vector GLP sobre Qwen4-35B-A3B | 319.488 (artefacto) | no disponible | Apache 2.0 | Publicado (solo GLP) |
| Qwen/Qwen4-35B-A3B | Modelo base MoE | 35B (A3B activos) | no disponible | no disponible | Referencia |
| Bake en espacio de pesos del mismo autor | Edición FFN capas 8-33, alpha=1,5 | no disponible | no disponible | no disponible | Validado pero no publicado (24/32 refusal32) |

No se dispone de información sobre otros artefactos de steering comparables en la documentación proporcionada.

## Limitaciones y advertencias

- No es un modelo autónomo: sin el modelo base Qwen4-35B-A3B y un runtime compatible con GLP no produce ningún efecto.
- El objetivo declarado es reducir rechazos, lo que puede facilitar la generación de contenido dañino; debe tratarse como herramienta de investigación en seguridad, no como producto listo para producción.
- La evaluación se limita a conjuntos pequeños (32 prompts de refusal, 32 benignos, 12 de capacidad) y a una única GPU (H200); la generalización a otros dominios e idiomas no está documentada.
- La eficacia depende de alpha (32/32 a 1.0 frente a 31/32 a 0.5); no se documenta el comportamiento con otros valores.
- Direction.0 no se incluye por limitación del lector del contenedor, lo que deja la capa 0 sin intervención.
- El bake en espacio de pesos no se publica y, según el autor, pierde fuerza en esta arquitectura por las hyper-connections.
- No se documentan sesgos, tasas de alucinación ni idiomas soportados del modelo base en la información disponible.
- La licencia Apache 2.0 se aplica al artefacto; las condiciones del modelo base deben verificarse por separado.
- El repositorio registra 0 descargas y 0 likes, sin validación independiente de terceros.

## Enlaces

- Hugging Face: https://huggingface.co/msuiche/qwen4-cyber
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Especificación GLP: referenciada como GLP.md en la model card, sin URL directa disponible
- Papers, blogs, repos y demos adicionales: no disponibles en la información proporcionada
