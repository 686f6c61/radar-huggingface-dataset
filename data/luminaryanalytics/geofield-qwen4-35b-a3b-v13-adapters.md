# LuminaryAnalytics/GeoField-Qwen4-35B-A3B-v13-Adapters

## Resumen

GeoField-Qwen4-35B-A3B-v13-Adapters es un conjunto de adaptadores LoRA para el modelo base Qwen/Qwen4-35B-A3B, desarrollados por LuminaryAnalytics. Se trata de un ajuste fino selectivo sobre el backbone denso del modelo, orientado a tareas de razonamiento, código y flujos agénticos, entrenado mediante RLVR (reinforcement learning with verifiable rewards).

La propuesta técnica es quirúrgica: solo se adaptan 190 proyecciones del backbone denso (atención completa, expertos compartidos y proyecciones de salida de atención lineal GatedDeltaNet), dejando intactos los pesos MoE enrutados, la visión y el módulo MTP. El resultado son 22.609.920 parámetros entrenables, un 0,06 % del modelo base, con rango 32 y alpha 64.

Su relevancia radica en que demuestra que un ajuste LoRA muy pequeño y bien dirigido puede mejorar de forma medible el razonamiento matemático y la generación de código en un MoE grande, manteniendo el coste de entrenamiento y de almacenamiento muy bajo (el repositorio ocupa 0,1 GB).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptadores LoRA sobre Qwen/Qwen4-35B-A3B (backbone denso: atención completa, expertos compartidos y GatedDeltaNet) |
| Parametros totales | No disponible para el modelo base; adaptadores: 22.609.920 parámetros entrenables |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Adaptadores en BF16; el modelo base tiene GGUF Q4_K_M y Q2_K publicados aparte |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Adaptadores LoRA (safetensors, presumiblemente; no confirmado en la información) |

## Arquitectura y entrenamiento

El modelo base Qwen/Qwen4-35B-A3B es un transformer MoE con atención híbrida: atención completa combinada con capas GatedDeltaNet de atención lineal, además de un módulo MTP (multi-token prediction) y capacidades de visión. Los adaptadores LoRA se aplican exclusivamente sobre 190 proyecciones del backbone denso: 40 proyecciones de atención completa (q, k, v, o), 120 proyecciones de expertos compartidos (gate, up, down) y 30 proyecciones de salida de atención lineal (`linear_attn.out_proj`). No se tocan pesos de expertos enrutados, visión ni MTP.

La configuración LoRA es r=32, alpha=64, scale=2.0. El entrenamiento emplea RLVR (reinforcement learning with verifiable rewards), una técnica que optimiza el modelo frente a recompensas verificables automáticamente, típica en tareas de matemáticas y código. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases adicionales de DPO o SFT.

## Capacidades

- Generación de texto y razonamiento matemático de alto nivel (resultados reportados en AIME 24+25 y AIME 25).
- Generación de código y resolución de problemas de programación (LCB-v6 Pass@1 y 2-Turn).
- Razonamiento científico (GPQA-Diamond).
- Comportamiento agéntico multi-paso: tareas multi-archivo en Python, JavaScript y Rust con parada limpia al completar.
- Tool calling y function calling: no confirmado explícitamente en la información disponible, aunque el entrenamiento agéntico sugiere soporte.
- Capacidades multilingües: no disponible.
- Capacidades de visión: el modelo base las tiene, pero los adaptadores no tocan pesos de visión, por lo que se conservan las del base sin modificar.
- Modo de razonamiento extendido: no confirmado en la información disponible.

## Casos de uso

- Resolución de problemas matemáticos competitivos: el modelo reporta un 83,33 % en AIME 24+25, lo que lo hace adecuado para pipelines de evaluación o asistencia en problemas de nivel olimpiada.
- Generación de código en producción: con un 80,00 % Pass@1 en LCB-v6, puede integrarse en asistentes de código o revisión automática de parches en CI/CD.
- Agentes de programación multi-archivo: el comportamiento reportado de parada limpia al completar tareas Polyglot-16 (Python, JS, Rust) sin lecturas distractoras lo hace apto para agentes que editan repositorios.
- Razonamiento científico asistido: el 79,29 % en GPQA-Diamond permite usarlo como apoyo en preguntas de nivel posgrado en física, química o biología.
- Evaluación de modelos y benchmarking interno: al ser un adaptador pequeño y reproducible, sirve para estudiar el efecto de LoRA selectivo sobre MoE en experimentos de investigación.
- Despliegue con cuantización agresiva: al existir GGUF Q4_K_M y Q2_K del modelo base con adaptadores, puede ejecutarse en entornos con VRAM limitada para prototipos.
- Ajuste adicional sobre dominio específico: al ser un adaptador LoRA sobre un base abierto, se puede componer con otros adaptadores o continuar el ajuste con datos propios.

## Benchmarks y rendimiento

| Benchmark | Resultado reportado |
|---|---|
| Tier-1 Macro Average | 80,87 % |
| AIME 24+25 | 83,33 % (récord reportado por el autor) |
| AIME 25 | 83,33 % (récord reportado por el autor) |
| LCB-v6 Pass@1 | 80,00 % |
| LCB-v6 2-Turn | 85,00 % |
| GPQA-Diamond | 79,29 % |
| Polyglot-16 (Python/JS/Rust) | 100 % de parada limpia en tareas aprobadas, 0 llamadas post-pass, 0 lecturas distractoras |

No se han publicado resultados comparativos frente a otros modelos en la información disponible; los datos anteriores son los reportados por el autor en la model card y no se han verificado de forma independiente.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Depende del modelo base Qwen4-35B-A3B y de la cuantización elegida.
- GPU recomendadas: no disponible. Por el tamaño del base (35B totales, 3B activos), se requiere al menos una GPU con suficiente VRAM para el backbone; no se especifican modelos concretos.
- Cabe en GPU de consumo: no confirmado. Con cuantización Q2_K o Q4_K_M del base podría ser viable en GPUs de 24 GB o más, pero no hay datos verificados.
- Opciones de despliegue: el autor publica GGUF (Q4_K_M, Q2_K), lo que sugiere compatibilidad con llama.cpp y derivados como Ollama o LM Studio. No se mencionan vLLM ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la información disponible. Como referencia estructural, el modelo base Qwen/Qwen4-35B-A3B es el punto de comparación natural: este adaptador añade 22,6 M de parámetros entrenables (0,06 % del base) y reporta mejoras en AIME, LCB-v6 y GPQA-Diamond, pero no se ofrecen cifras del base sin adaptar para cuantificar la ganancia.

## Limitaciones y advertencias

- Los benchmarks son autoinformados por el autor y no se han verificado de forma independiente; deben tomarse con cautela.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, lo que indica una adopción muy limitada y ausencia de validación comunitaria.
- No se documentan sesgos conocidos, composición del dataset de entrenamiento ni idiomas soportados.
- Riesgo de alucinación: no evaluado en la información disponible; como todo modelo de lenguaje, existe.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base Qwen4-35B-A3B, que puede tener términos adicionales.
- Los adaptadores no modifican visión ni MTP; cualquier mejora reportada no aplica a esas capacidades.
- No se especifica la longitud de contexto efectiva tras el ajuste.
- El nombre del modelo incluye "v13" y "v1.7.0", lo que sugiere iteraciones previas; no hay información sobre estabilidad entre versiones.

## Enlaces

- Hugging Face (adaptadores): https://huggingface.co/LuminaryAnalytics/GeoField-Qwen4-35B-A3B-v13-Adapters
- Hugging Face (GGUF): https://huggingface.co/LuminaryAnalytics/GeoField-Qwen4-35B-A3B-v13-GGUF
- Repositorio de código y benchmarks: https://github.com/LA-Rich/GeoField
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
