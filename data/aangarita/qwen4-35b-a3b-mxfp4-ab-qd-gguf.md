# aangarita/QWEN4-35b-A3B-mxfp4-AB-QD-GGUF

## Resumen

QWEN4-35b-A3B-mxfp4-AB-QD-GGUF es una compilación GGUF cuantizada del modelo base Qwen/Qwen3.5-35B-A3B, una arquitectura Mixture-of-Experts (MoE) con 35 mil millones de parámetros totales y aproximadamente 3 mil millones de parámetros activos por token. El empaquetado lo firma el usuario aangarita (referido como "eloperadorcosmico" en la model card) y está diseñado específicamente para ejecutar el modelo en estaciones de trabajo con VRAM moderada mediante rotación dinámica de expertos entre CPU y GPU en llama.cpp.

La variante aplica tres transformaciones principales: abliteración (neutralización de direcciones de rechazo mediante intervención sobre activaciones), eliminación de tensores multimodales para dejar el modelo como puramente textual, y una cuantización híbrida que preserva atención, router y embeddings en Q8_0/BF16 mientras comprime los expertos feed-forward a MXFP4 (4 bits con microscaling). El resultado es un único archivo de 42,1 GB que cabe en configuraciones de 6-16 GB de VRAM más 48-64 GB de RAM del sistema.

El modelo resulta relevante porque demuestra una estrategia práctica de despliegue para MoE de gran tamaño en hardware de consumo: la baja tasa de activación (A3B) permite mantener velocidad de generación aceptable incluso cuando los expertos residen en RAM y se transfieren bajo demanda. La licencia Apache 2.0 del modelo base facilita su uso comercial, aunque la abliteración y la cuantización introducen caveats que conviene evaluar antes de llevarlo a producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) transformer, variante Qwen3.5 |
| Parametros totales | 56.376.690.560 (según safetensors del modelo base); la model card declara 35B |
| Parametros activos | ~3B por token (denominación A3B) |
| Longitud de contexto | Hasta 32768 tokens en los ejemplos de llama.cpp de la model card; máximo nativo del modelo base no disponible |
| Tipos de cuantizacion | Híbrida: atención, router y embeddings en Q8_0/BF16; expertos feed-forward en MXFP4 (4 bits) |
| Idiomas soportados | Español e inglés (según tags y model card); cobertura del modelo base no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (archivo único `QWEN4-35b-A3B-mxfp4-AB-QD.gguf`, 42,1 GB) |

## Arquitectura y entrenamiento

El modelo base es un transformer con arquitectura Mixture-of-Experts de la familia Qwen3.5, con 35B parámetros totales y aproximadamente 3B activos por token. La capa de enrutamiento (router) selecciona un subconjunto de expertos feed-forward por token, lo que reduce el coste computacional por token en comparación con un modelo denso del mismo tamaño. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base empleó RLHF o DPO; esos datos no están disponibles en la información proporcionada.

La compilación de aangarita introduce dos modificaciones sobre el modelo base. La primera es la abliteración: se neutralizan las direcciones ortogonales asociadas al rechazo mediante intervención sobre activaciones, con el objetivo de eliminar falsos positivos de negativa sin degradar razonamiento, código ni seguimiento de instrucciones (según declara el autor). La segunda es la cuantización dinámica híbrida: las capas de atención (`attn_q`, `attn_k`, `attn_v`, `attn_output`), el router y los embeddings se preservan en Q8_0/BF16, mientras que los expertos feed-forward (`ffn_*_exps`) se comprimen a MXFP4. Esta asimetría busca mantener decisiones de enrutamiento estables y coherencia semántica en contexto largo, al tiempo que reduce la huella por experto y el tráfico PCIe durante la rotación CPU↔GPU. También se han eliminado los tensores multimodales para dejar el modelo como puramente textual.

## Capacidades

- Generación de texto conversacional y multi-turno, con soporte de contexto hasta 32768 tokens en las configuraciones documentadas.
- Razonamiento analítico multi-paso y seguimiento de instrucciones, según declara el autor tras la abliteración.
- Generación de código y tareas de programación, mencionadas explícitamente como capacidades preservadas.
- Rotación dinámica de expertos en llama.cpp mediante `-ot` y descarga selectiva de capas a CPU.
- Compatibilidad con Flash Attention (`-fa`) y ejecución en `llama-cli` y `llama-server`.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente o razonamiento multi-paso autónomo: no disponible en la información proporcionada.
- Capacidades multimodales (visión, audio): eliminadas explícitamente en esta compilación (text-only).
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Despliegue en estaciones de trabajo con GPU de consumo: el esquema de rotación de expertos permite ejecutar un MoE de 35B en configuraciones de 6-16 GB de VRAM más 48-64 GB de RAM, usando `-ot "\.ffn_.*_exps\.=CPU"` para mantener atención y router en GPU mientras los expertos se transfieren desde RAM.
- Servicio de chat multi-turno con contexto largo: con `-c 32768` y `llama-server`, el modelo puede atender conversaciones extensas manteniendo la caché KV en VRAM y rotando expertos, adecuado para asistentes técnicos o documentación interactiva.
- Generación de código en entornos locales: la preservación de atención y router en alta precisión busca mantener calidad en tareas de programación, y el formato GGUF permite integrarlo en flujos de trabajo con llama.cpp sin dependencia de servicios en la nube.
- Investigación sobre abliteración: la variante permite estudiar el efecto de la neutralización de direcciones de rechazo sobre el comportamiento del modelo, comparándola con el modelo base Qwen3.5-35B-A3B.
- Prototipado de aplicaciones en español e inglés: los tags declaran soporte para ambos idiomas, lo que permite construir demos bilingües sin infraestructura dedicada.
- Evaluación de cuantización MXFP4 en MoE: el empaquetado sirve como banco de pruebas para medir la degradación de calidad al comprimir expertos a 4 bits manteniendo el tronco en alta precisión.
- Inferencia en servidores con GPU de 48 GB o más: la carga completa en GPU (`-ngl 99` sin `-ot`) permite aprovechar toda la capacidad del modelo sin rotación, con mayor throughput.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: 6-16 GB para modo rotación de expertos (tronco, router y caché KV en GPU; expertos en RAM); 16-24 GB para modo híbrido parcial (primeros bloques de expertos en GPU); 48 GB o más para carga completa en GPU.
- RAM del sistema: 48-64 GB recomendados para el modo de rotación, dado que el archivo completo ocupa 42,1 GB.
- GPU recomendadas: no se especifican modelos concretos en la model card; el autor menciona compatibilidad con CUDA y Flash Attention. Por los rangos de VRAM indicados, encajan GPU consumer de gama alta (RTX 3090, RTX 4090) y profesionales (A100, H100) para carga completa.
- Cabe en GPU consumer: sí, en modo rotación o híbrido parcial; la carga completa requiere 48 GB o más, fuera del alcance de GPU consumer convencionales.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`); otros motores compatibles con GGUF no se detallan en la información proporcionada.
- Latencia y throughput estimados: no disponibles; la model card solo afirma que la baja tasa de activación (A3B) mantiene velocidad de generación alta incluso con rotación de expertos desde RAM, sin cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| QWEN4-35b-A3B-mxfp4-AB-QD-GGUF | 35B (56,4B según safetensors) | ~3B | hasta 32768 en ejemplos | Apache 2.0 | GGUF | Abliterado, text-only, MXFP4 en expertos |
| Qwen/Qwen3.5-35B-A3B (base) | 35B (56,4B según safetensors) | ~3B | no disponible | Apache 2.0 | safetensors | Modelo original sin abliterar ni cuantizar |
| Otras variantes GGUF de Qwen3.5-35B-A3B | 35B | ~3B | no disponible | Apache 2.0 | GGUF | No se dispone de datos de benchmarks para comparar rendimiento |

No se dispone de resultados de benchmarks que permitan comparar el rendimiento de esta variante con alternativas de la misma categoría.

## Limitaciones y advertencias

- La abliteración elimina direcciones de rechazo, lo que puede aumentar la probabilidad de generar contenido que el modelo base rechazaría; requiere filtros adicionales en producción.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se han publicado evaluaciones específicas para esta variante.
- La cuantización MXFP4 en los expertos puede degradar la calidad respecto al modelo base en tareas sensibles; no se han publicado mediciones de esta degradación.
- El contexto documentado llega a 32768 tokens en los ejemplos, pero el máximo nativo del modelo base no está disponible.
- La cobertura idiomática declarada se limita a español e inglés; el comportamiento en otros idiomas no está documentado.
- La model card declara 35B parámetros totales, mientras que los safetensors del modelo base registran 56.376.690.560 parámetros; esta discrepancia debe verificarse antes de dimensionar infraestructura.
- El modelo es text-only: no admite entradas de imagen, audio u otras modalidades.
- Aunque la licencia es Apache 2.0, el uso comercial de una variante abliterada puede conllevar riesgos reputacionales y de cumplimiento que conviene evaluar jurídicamente.
- El repo tiene 0 likes y 644 descargas en el momento de la consulta, lo que indica validación comunitaria limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aangarita/QWEN4-35b-A3B-mxfp4-AB-QD-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-35B-A3B
- llama.cpp (repositorio del motor de inferencia): https://github.com/ggml-org/llama.cpp
- No se han encontrado en la información proporcionada papers, blogs, demos ni otros repositorios adicionales.
