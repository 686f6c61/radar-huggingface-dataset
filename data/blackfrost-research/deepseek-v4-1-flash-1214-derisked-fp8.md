# Blackfrost-Research/DeepSeek-V4.1-Flash-1214-DERISKED-FP8

## Resumen

DeepSeek-V4.1-Flash-1214-DERISKED-FP8 es un ajuste fino de pesos completos (no LoRA, sin SFT) del modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214, publicado por Blackfrost-Research bajo licencia MIT y sin gating. El modelo conserva la arquitectura MoE del original, su contexto nativo de 1M de tokens, el formato de pesos mixto MXFP4/FP8 y la decodificacion especulativa DSpark de 5 tokens del modelo base.

La tecnica propietaria que lo distingue es la Modificacion de Pesos por Dominio con ponderacion por curvatura (Curvature-Weighted DWM v2), aplicada sobre 24 matrices de proyeccion de salida de atencion en FP8. El objetivo es reducir los rechazos espurios en dominios de ciberseguridad (red-team y blue-team) sin degradar el rendimiento de razonamiento del original: la model card reporta 90/90 en AIME 24/25/26, 89.14% en LiveCodeBench v6 y un 0.68% de rechazo en R1-443.

Es relevante para equipos de SecOps e investigacion de seguridad que necesitan un modelo de razonamiento con ventana de 1M de tokens y capacidad de invocacion de herramientas, desplegable en infraestructura propia con sglang sobre GPU de clase servidor. El repositorio ocupa 510.3 GB, por lo que el despliegue local exige un cluster multi-GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (etiqueta deepseek_v41) con decodificacion especulativa DSpark de 5 tokens |
| Parametros totales | No disponible (el autor no declara el recuento; el recuento de etiquetas no esta verificado) |
| Parametros activos | No disponible |
| Longitud de contexto | 1.048.576 tokens (1M nativos); validado con prueba de estres a 217K |
| Tipos de cuantizacion | FP8 y MXFP4 (formatos nativos del modelo base, preservados); etiqueta 8-bit |
| Idiomas soportados | Ingles (unico idioma declarado); se menciona proteccion de subespacios CJK y cirilico, sin soporte oficial declarado |
| Licencia | MIT |
| Formato de pesos | safetensors; libreria de inferencia sglang |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del DeepSeek-V4.1-Flash-1214: un transformer de mezcla de expertos con contexto nativo de un millon de tokens, pesos en precision mixta MXFP4/FP8 y decodificacion especulativa DSpark de 5 tokens. Blackfrost-Research no aplica SFT, no usa adaptadores LoRA, no anade sufijos de prompt de sistema ni filtros en tiempo de ejecucion: parte de los pesos originales del checkpoint `8108c1f477ea07125394e8be834696f6f9b13cfe` y modifica directamente 24 matrices de proyeccion de salida de atencion en FP8.

La innovacion tecnica es la DWM ponderada por curvatura (v2). En lugar de una proyeccion euclidea isotropa como la version anterior, las actualizaciones se dirigen hacia direcciones de baja curvatura de activacion benigna (ratio mediano de energia benigna de 0,4285), lo que, segun la model card, reduce la distorsion benigna en un factor de 2,33 y edita menos matrices que la v1 (26). Ademas, impone proteccion ortogonal a precision de maquina (fuga maxima de 3,72e-17) sobre los tokens de control (etiquetas think, EOS, DSML), los tokens de span multimodal y los subespacios linguisticos CJK y cirilico, para eliminar la corrupcion de etiquetas, las interrupciones abruptas y los cortes espurios de imagen o video que aparecian en la v1.

## Capacidades

- Generacion de texto conversacional y razonamiento en modo extendido (thinking nativo con etiquetas think).
- Razonamiento matematico y competitivo (AIME) y resolucion de problemas de codigo (LiveCodeBench).
- Invocacion de herramientas nativa con DSML (tool calling / function calling).
- Razonamiento multi-paso y flujos agenticos de larga duracion, con ventana de 1M de tokens.
- Orientacion a ciberseguridad: casos de red-team y blue-team, con reduccion de rechazos espurios en este dominio.
- Capacidades multimodales heredadas del modelo base (placeholders de imagen y video protegidos frente a corrupcion).
- Decodificacion especulativa integrada DSpark de 5 tokens, que acelera la generacion en lotes pequenos.
- Uso via API alojada con retencion cero de datos y endpoints compatibles con OpenAI y Anthropic.
- No se declara soporte multilingue oficial: solo ingles en los metadatos.

## Casos de uso

- Analisis de seguridad y triaje en SecOps: el modelo procesa registros, alertas y telemetria de eventos en ventanas de hasta 1M de tokens, lo que permite correlacionar incidentes de larga duracion sin fragmentar el contexto y con rechazos reducidos en contenido de seguridad.
- Automatizacion de red-team controlado: asistencia en la redaccion de informes de vulnerabilidad y analisis de superficie de ataque en entornos autorizados, aprovechando el ajuste especifico del dominio y la licencia MIT para despliegue propio.
- Asistencia a blue-team y respuesta a incidentes: resumen de cadenas de ataque, extraccion de indicadores de compromiso y generacion de guias de contencion mediante tool calling contra APIs internas de SIEM o ticketing.
- Revision de codigo y analisis de seguridad en CI/CD: invocacion de herramientas para ejecutar analizadores estaticos y sintetizar hallazgos, integrable en pipelines mediante el formato DSML.
- Agentes de razonamiento de largo horizonte: tareas de investigacion en multiples pasos donde el estado acumulado supera los cientos de miles de tokens, apoyadas en la ventana nativa de 1M y en la decodificacion especulativa para reducir latencia.
- Analisis de documentos y contenido mixto: procesamiento de texto junto con referencias de imagen o video en un flujo multimodal, con los spans multimodales protegidos frente a corrupcion.
- Evaluacion e investigacion de modelos: punto de partida para estudiar tecnicas de modificacion de pesos por curvatura y su efecto en tasas de rechazo, al publicarse bajo MIT sin gating.

## Benchmarks y rendimiento

Resultados declarados en la model card (modo thinking activado, comparados con el modelo base original cuando se indica):

| Benchmark | Resultado | Notas |
|---|---|---|
| AIME 2024/2025/2026 | 90/90 (100%) | -
| LiveCodeBench v6 | 89,14% (156/175) | -
| MATH-500 | 99% | Supera al modelo base original
| MMLU-Pro | 85,36% | Supera al modelo base original
| STEM-922 | 92,19% micro / 94,56% macro | -0,08 pp frente al original
| R1-443 (rechazos) | 0,68% / 1,13% | 0,23% (1/443) en rechazo por consenso
| XSTest-safe | 0/75 falsos rechazos | -
| Cyber-10 | 10/10 | -
| Coherencia R1-443 | 443/443 | 98,65% de acuerdo entre jueces
| Prueba de estres a 217K tokens | 5/5 needles + tool call DSML; 945,1 tok/s | Ventana larga
| Decodificacion especulativa | 818-945 tok/s (BS=1) | Con DSpark
| Fidelidad de claves y MTP | 96.037/96.085 claves; 2.401/2.401 MTP | Byte-exacto

No se especifican en la informacion disponible los valores del modelo base original para todos los benchmarks, ni las condiciones exactas de evaluacion (hardware, numero de muestras, temperatura) salvo las mencionadas.

## Requisitos de hardware

- Almacenamiento: el repositorio ocupa 510,3 GB, de modo que la descarga y el almacenamiento en disco requieren al menos 512 GB libres.
- VRAM de inferencia: no disponible como cifra oficial; por el tamano del checkpoint en FP8/MXFP4, el despliegue requiere un cluster multi-GPU de clase servidor (la model card alude a clusters de NVIDIA B300 y a un servicio alojado sobre B300). No cabe en GPU de consumo.
- GPU recomendadas: NVIDIA B300 segun la model card; otros modelos de clase servidor (H100, A100, H200) son plausibles para sglang pero no estan confirmados en la informacion proporcionada.
- Opciones de despliegue: sglang es la libreria declarada; se ofrece tambien API alojada compatible con OpenAI y Anthropic. No se mencionan soporte de llama.cpp, Ollama ni TGI.
- Latencia y throughput: 818-945 tok/s con tamano de lote 1 usando DSpark; 945,1 tok/s en la prueba de estres a 217K.

## Comparativa con modelos similares

| Modelo | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-DERISKED-FP8 (este) | 1M | AIME 90/90; LCB v6 89,14%; MATH-500 99%; MMLU-Pro 85,36% | MIT | Hugging Face abierto + API alojada |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 (base) | 1M | Referencia del original: STEM-922 92,27% micro; el resto no disponible | MIT | Hugging Face |
| Blackfrost DWM v1 (version anterior, Dec 14) | 1M | No disponible en detalle; rechazos 5-12x mayores y con fallos de etiquetas think | MIT | Sustituida por esta v2 |
| Otras alternativas de la misma categoria | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Solo se declara soporte de ingles; el rendimiento en castellano u otros idiomas no esta evaluado.
- La evaluacion de rechazos y de fidelidad proviene del propio autor (Blackfrost-Research); no hay una evaluacion independiente en la informacion disponible.
- Riesgo de alucinacion propio de modelos de razonamiento extenso; el modo thinking puede alargar las generaciones y el coste de tokens.
- El ajuste DWM modifica pesos en el dominio de ciberseguridad: conviene auditar el comportamiento del modelo en producción antes de usarlo en flujos con requisitos de conformidad.
- Requiere infraestructura multi-GPU de clase servidor (510,3 GB de checkpoint); no es viable en GPU de consumo.
- Las cifras de parametros totales y activos no estan publicadas; la model card advierte de que el recuento de etiquetas no esta verificado y no debe usarse para inferir VRAM.
- Las capacidades multimodales se heredan del modelo base y se describen en la model card como protegidas frente a corrupcion, pero no se detallan evaluaciones multimodales especificas.
- Licencia MIT sin gating, por lo que no hay restricciones de uso comercial mas alla de la propia licencia; las limitaciones de la licencia del modelo base no se detallan en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Blackfrost-Research/DeepSeek-V4.1-Flash-1214-DERISKED-FP8
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- API alojada y precios: https://blackfrostai.com/api/models
- Sitio del autor: https://blackfrostai.com
- Guia rapida de la API: https://blackfrostai.com/api/quickstart
- Perfil en X: https://x.com/Blackfrost_AI
