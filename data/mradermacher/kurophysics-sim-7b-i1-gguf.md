# mradermacher/KuroPhysics-Sim-7B-i1-GGUF

## Resumen

KuroPhysics-Sim-7B-i1-GGUF es la versión cuantizada en formato GGUF del modelo engenho-ai/KuroPhysics-Sim-7B, publicada por el cuantizador mradermacher. El modelo base es un transformer de 7.615.616.512 parámetros (aproximadamente 7,6 mil millones) especializado en física, robótica y simulación, desarrollado por engenho-ai dentro de su línea "Kuro". Esta versión i1 incorpora cuantizaciones con imatrix (importance matrix) que mejoran la calidad respecto a las cuantizaciones estáticas tradicionales para el mismo tamaño de archivo.

El modelo está orientado a tareas de razonamiento físico y simulación robótica, con soporte bilingüe portugués-inglés, y se distribuye bajo licencia Apache 2.0. Su relevancia radica en que ofrece un modelo de dominio específico (física y robótica) en un rango de tamaño (7B) que cabe en GPUs de consumo mediante cuantización, lo que facilita su despliegue local en entornos de investigación y prototipado sin depender de infraestructura en la nube.

El repositorio incluye un conjunto amplio de cuantizaciones que van desde IQ1_S (2,0 GB) hasta Q6_K (6,4 GB), además del archivo imatrix para generar cuantizaciones propias. La fecha de creación indicada es 2026-11-27 y acumula 7148 descargas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (detalles específicos no disponibles) |
| Parámetros totales | 7.615.616.512 (aproximadamente 7,6B) |
| Parámetros activos | no disponible (no es MoE según los datos) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, IQ3_XS, Q3_K_S, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, IQ4_NL, Q4_0, Q4_K_S, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K (i1/imatrix) |
| Idiomas soportados | portugués (pt), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizado); pesos originales del modelo base presumiblemente safetensors (no confirmado en la información disponible) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base más allá de tratarse de un transformer de aproximadamente 7,6 mil millones de parámetros. No se especifican en la documentación proporcionada el número de capas, la dimensión oculta, el mecanismo de atención (si es estándar, GQA o similar), ni innovaciones como decodificación especulativa o atención lineal. El pipeline declarado es "robotics", lo que sugiere un ajuste orientado a tareas de robótica y simulación física.

Tampoco se dispone de datos sobre el volumen de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF, DPO o ajuste supervisado. La model card del repositorio cuantizado se limita a describir el proceso de cuantización (weighted/imatrix quants) y a listar los archivos generados, sin aportar detalles sobre el entrenamiento del modelo original. La etiqueta "imatrix" indica que las cuantizaciones se generaron usando una matriz de importancia calculada sobre datos de calibración, lo que típicamente reduce la perplejidad en comparación con cuantizaciones estáticas del mismo tamaño.

## Capacidades

- Generación de texto conversacional en portugués e inglés (etiqueta "conversational").
- Razonamiento orientado a física y simulación (etiquetas "physics", "simulation").
- Aplicaciones de robótica (pipeline "robotics").
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües limitadas a portugués e inglés.
- Capacidades especiales (modo thinking, visión, audio): no disponible en la información proporcionada.

## Casos de uso

- Simulación física para robótica: el modelo puede generar descripciones y razonamientos sobre dinámica de cuerpos, trayectorias y parámetros físicos, adecuado por su ajuste específico al dominio "physics/simulation".
- Prototipado de controladores robóticos: útil para generar pseudocódigo o lógica de control en fases tempranas de diseño, gracias a su orientación al pipeline de robótica.
- Asistencia en investigación académica en portugués: su soporte nativo de portugués permite redactar y razonar sobre problemas de física en ese idioma, algo poco común en modelos de 7B.
- Despliegue local en laboratorios: las cuantizaciones Q4_K_M (4,8 GB) permiten ejecutarlo en GPUs de consumo para experimentación sin conexión.
- Generación de documentación técnica bilingüe: puede producir explicaciones de conceptos físicos en inglés y portugués para material docente o manuales.
- Educación y tutoría en física: adecuado para responder preguntas conceptuales y resolver problemas introductorios, con la cautela de verificar resultados numéricos.
- Integración en pipelines de simulación como generador de escenarios: puede producir descripciones textuales de configuraciones de simulación que luego se parsean a parámetros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (según cuantización): IQ1_S ~2,0 GB; IQ2_M ~2,9 GB; IQ3_M ~3,7 GB; Q4_K_M ~4,8 GB; Q5_K_M ~5,5 GB; Q6_K ~6,4 GB. Añadir aproximadamente 1-2 GB adicionales para el contexto KV cache según la longitud de contexto.
- GPU recomendadas: RTX 3060 12 GB, RTX 4070, RTX 4090 para cuantizaciones Q4-Q6; A100/H100 para despliegues de mayor throughput o FP16.
- Cabe en GPU de consumo: sí, desde GPUs de 4-6 GB con cuantizaciones IQ2/IQ3, y cómodamente en 8-12 GB con Q4_K_M o Q5_K_M.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y servidores compatibles con GGUF (endpoints_compatible según etiquetas). vLLM y TGI no soportan GGUF de forma nativa general, por lo que requerirían el modelo base en safetensors.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| KuroPhysics-Sim-7B-i1-GGUF | ~7,6B | no disponible | Apache 2.0 | GGUF | Especializado en física/robótica, pt/en |
| Mistral-7B-Instruct | ~7,2B | 32k (v0.2) | Apache 2.0 | safetensors, GGUF | Generalista, ampliamente usado |
| Qwen2.5-7B-Instruct | ~7,6B | 128k | Apache 2.0 | safetensors, GGUF | Generalista, multilingüe amplio |
| Llama-3.1-8B-Instruct | ~8B | 128k | Llama 3.1 Community | safetensors, GGUF | Generalista, requiere aceptar licencia |

La comparación de rendimiento no está disponible al no publicarse benchmarks del modelo Kuro. Los modelos alternativos son generalistas, mientras que KuroPhysics-Sim-7B se posiciona como especializado en física y robótica, lo que puede suponer una ventaja en ese dominio concreto a costa de menor cobertura general.

## Limitaciones y advertencias

- No se dispone de información sobre sesgos conocidos del modelo base.
- Riesgo de alucinación inherente a modelos de 7B, especialmente en cálculos físicos y numéricos; se recomienda verificación.
- Longitud de contexto no documentada, lo que dificulta planificar usos con documentos largos.
- Soporte limitado a portugués e inglés; otros idiomas pueden degradarse notablemente.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base original por si hubiera restricciones adicionales no reflejadas.
- Las cuantizaciones IQ1 e IQ2 (2,0-2,9 GB) degradan la calidad de forma significativa; el propio autor las etiqueta como "for the desperate" o "lower quality".
- Es una cuantización de terceros (mradermacher), no una publicación oficial de engenho-ai; para producción crítica se recomienda validar contra el modelo base.
- No hay información sobre tool calling ni soporte de agentes, por lo que no debe asumirse su disponibilidad.

## Enlaces

- Repositorio Hugging Face (cuantizado): https://huggingface.co/mradermacher/KuroPhysics-Sim-7B-i1-GGUF
- Modelo base: https://huggingface.co/engenho-ai/KuroPhysics-Sim-7B
- Cuantizaciones estáticas del mismo modelo: https://huggingface.co/mradermacher/KuroPhysics-Sim-7B-GGUF
- Página de descargas del cuantizador: https://hf.tst.eu/model#KuroPhysics-Sim-7B-i1-GGUF
- FAQ y solicitudes de cuantización: https://huggingface.co/mradermacher/model_requests
- Guía de uso de GGUF (referencia TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Análisis de tipos de cuantización (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
