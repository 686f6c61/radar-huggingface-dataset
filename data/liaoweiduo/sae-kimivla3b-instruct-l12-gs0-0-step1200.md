# liaoweiduo/sae-kimivla3b-instruct-l12-gs0.0-step1200

## Resumen

SAE (sparse autoencoder) TopK entrenado sobre la capa 12 del decodificador de moonshotai/Kimi-VL-A3B-Instruct, un modelo vision-lenguaje de tipo MoE. Lo publica el usuario liaoweiduo como artefacto de interpretabilidad: no es un modelo generativo, sino una herramienta de analisis que descompone la representacion residual del modelo base en 65.536 caracteristicas dispersas y reconstruye la activacion original.

El SAE se entrena desde cero durante 1.200 pasos de optimizador sobre 120.000 ejemplos imagen-texto (56.097.958 tokens), con capturas obtenidas primero con Transformers (30 pasos) y despues con vLLM. La anchura de entrada es 2.048 y se emplea TopK con k = 256, sin penalizaciones de esparsidad de grupo ni exclusivas.

Es relevante porque permite inspeccionar que caracteristicas activa Kimi-VL-A3B-Instruct en una capa intermedia concreta, lo que sirve para estudios de interpretabilidad mecanicista, deteccion de caracteristicas de dominio y analisis de comportamiento del modelo base sin reentrenarlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sparse autoencoder TopK sobre el residual stream de la capa 12 del decodificador del modelo base |
| Parametros totales | No disponible (el repo ocupa 1,1 GB; los tensores se guardan en FP32) |
| Parametros activos | No aplica al SAE; el modelo base Kimi-VL-A3B-Instruct es MoE |
| Longitud de contexto | No disponible (depende del modelo base) |
| Tipos de cuantizacion | No disponible; los pesos del SAE se distribuyen en FP32 |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors (adapter_model.safetensors con cuatro tensores FP32 en layout TOPK_SAE) |

## Arquitectura y entrenamiento

El SAE reconstruye el residual stream inmediatamente despues del bloque decodificador 12 (indexado desde cero) de moonshotai/Kimi-VL-A3B-Instruct. La captura se toma de `language_model.model.layers.12` (primer elemento en salidas de tipo tupla), antes del bloque siguiente. La anchura de entrada es 2.048, el diccionario tiene 65.536 caracteristicas y se aplica TopK con k = 256. El forward consiste en restar `sae_b_dec` a la entrada, proyectar con `sae_encoder`, aplicar ReLU y topk(256), y reconstruir con `sae_W_dec` mas `sae_b_dec`.

El entrenamiento parte de cero y completa 1.200 pasos de optimizador con 120.000 ejemplos imagen-texto y 56.097.958 tokens. Las penalizaciones de esparsidad de grupo y exclusivas estan desactivadas (el nombre del repo incluye `gs0.0`). Las capturas se generaron con Transformers en los primeros 30 pasos y con vLLM despues. El token predicho final se excluyo del conjunto de entrenamiento. El adaptador no sigue el formato estandar de PEFT: `adapter_config.json` describe el modelo base y el punto de captura, y `adapter_model.safetensors` contiene el layout personalizado TOPK_SAE.

## Capacidades

- Descomposicion de activaciones en 65.536 caracteristicas dispersas con k = 256 activas por token.
- Reconstruccion del residual stream de la capa 12 del modelo base.
- Extraccion de indices y valores de las caracteristicas activas por token, util para analisis de atribucion.
- Integracion con el modelo base Kimi-VL-A3B-Instruct, que combina vision y lenguaje; el SAE opera sobre la parte de lenguaje.
- No realiza generacion de texto, razonamiento, codigo ni tool calling por si mismo: es un modulo de analisis.
- No soporta agentes ni razonamiento multi-paso de forma autonoma.
- Capacidades multilingues no disponibles (heredadas del modelo base, no documentadas en esta ficha).

## Casos de uso

- Interpretabilidad mecanicista: ejecutar Kimi-VL-A3B-Instruct sobre un corpus controlado, capturar la salida de la capa 12 y usar el SAE para identificar que caracteristicas se activan ante conceptos concretos (por ejemplo, objetos en imagenes o entidades nombradas).
- Analisis de sesgos: comparar patrones de activacion de caracteristicas entre subconjuntos del dataset (genero, etnia, dominio) para detectar representaciones sesgadas en la capa 12.
- Deteccion de caracteristicas de dominio: entrenar clasificadores lineales sobre las activaciones dispersas para localizar direcciones asociadas a temas especificos (medicina, legal, codigo) y estudiar su influencia en la salida.
- Investigacion de seguridad: monitorizar caracteristicas asociadas a contenido danino o a comportamientos de rechazo, como base para tecnicas de steering o filtrado en inferencia.
- Estudio de modelos vision-lenguaje: analizar como se integran las senales visuales en el residual stream del LLM comparando prompts con y sin imagen en la misma capa.
- Reproduccion de experimentos de esparsidad: servir como punto de comparacion frente a otros SAE entrenados con distintas penalizaciones (por ejemplo, variantes con `gs` distinto de 0) sobre el mismo punto de captura.
- Auditoria de checkpoints: caracterizar cambios en la representacion interna entre versiones del modelo base usando el mismo SAE como sonda fija.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia del SAE: los cuatro tensores FP32 con anchura 2.048 y 65.536 caracteristicas ocupan aproximadamente 1,1 GB; el pico de memoria depende del tamano del lote de tokens. Con lotes pequenos (por ejemplo, 256 tokens) el consumo adicional es de unos pocos cientos de MB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM libre junto al modelo base. Para el modelo base Kimi-VL-A3B-Instruct se requiere hardware acorde a un MoE de ~3B parametros activos, no especificado en la informacion disponible.
- Cabe en GPU de consumo: si, el SAE por si solo cabe en GPUs consumer (RTX 3060, RTX 4090, etc.); el modelo base condiciona el requisito real.
- Opciones de despliegue: el SAE se carga con `safetensors` y `huggingface_hub`; no es compatible con PEFT estandar. El modelo base puede servirse con Transformers o vLLM, segun indica la model card.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han proporcionado datos de otros SAE entrenados sobre Kimi-VL-A3B-Instruct ni sobre modelos comparables en la informacion disponible.

## Limitaciones y advertencias

- Es un artefacto de interpretabilidad, no un modelo generativo: no debe usarse para tareas de inferencia directa.
- El adaptador no sigue el formato PEFT estandar; requiere cargar manualmente los tensores y aplicar la funcion de reconstruccion documentada.
- Solo cubre la capa 12 del decodificador; las conclusiones no se extrapolan automaticamente a otras capas.
- Entrenado con 1.200 pasos y 56 millones de tokens, un volumen relativamente bajo; la fidelidad de reconstruccion y la calidad de las caracteristicas no estan cuantificadas en la informacion disponible.
- Licencia no disponible: no se puede confirmar el uso comercial.
- Idiomas soportados no disponibles; el comportamiento multilingue depende del modelo base y no esta documentado aqui.
- Riesgo de alucinacion no aplica al SAE en si, pero las interpretaciones derivadas de sus caracteristicas deben validarse con experimentos controlados.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin senales de validacion por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/liaoweiduo/sae-kimivla3b-instruct-l12-gs0.0-step1200
- Modelo base: https://huggingface.co/moonshotai/Kimi-VL-A3B-Instruct
