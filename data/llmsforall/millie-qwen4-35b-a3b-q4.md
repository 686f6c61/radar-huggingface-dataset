# llmsforall/Millie-Qwen4-35B-A3B-Q4

## Resumen

Millie-Qwen4-35B-A3B-Q4 es una cuantización post-entrenada del modelo Qwen4-35B-A3B, publicada por el usuario llmsforall y empaquetada en formato GGUF para su ejecución con Millie Runtime, un motor de inferencia orientado a dispositivos locales (on-device). El modelo conserva la arquitectura MoE (Mixture of Experts) del checkpoint original, con 41.437.750.400 parámetros totales en los metadatos del Hub y aproximadamente 3B parámetros activos por token según la nomenclatura A3B.

La relevancia de esta versión radica en su enfoque en inferencia local: emplea pesos de expertos cuantizados en Q4_0 con agrupación de 32, hiperconexiones en Q8_0 y un embedding n-gram empaquetado en Q2, lo que reduce el tamaño del repositorio a 26,4 GB. El autor reporta una velocidad de decodificación de 51,1 tokens/s en un iPhone 18 Pro usando decodificación especulativa DFlash, lo que sitúa al modelo en el terreno de la inferencia móvil de alta capacidad.

La ficha se basa únicamente en la información disponible en el Hub y la model card; los datos no publicados se indican como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) basada en transformer; detalles internos no disponibles |
| Parametros totales | 41.437.750.400 (metadatos del Hub) |
| Parametros activos | Aproximadamente 3B (según nomenclatura A3B; no confirmado en la model card) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_0 (expertos, group-32), Q8_0 (hyperconnections), Q2 (n-gram embedding empaquetado) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (librería millie-runtime) |

## Arquitectura y entrenamiento

El modelo parte de Qwen4-35B-A3B, un modelo MoE con 41,4B parámetros totales y aproximadamente 3B activos por token. Millie-Qwen4-35B-A3B-Q4 es una versión post-entrenada y cuantizada específicamente para inferencia on-device con Millie Runtime. La cuantización emplea pesos de expertos Q4_0 con agrupación de 32, hiperconexiones en Q8_0 y un embedding n-gram empaquetado en Q2, una combinación diseñada para reducir el tamaño en disco y memoria sin degradar excesivamente la calidad.

El autor menciona el uso de expert-streaming routing con 64 expertos residentes por capa, un sesgo de enrutamiento de +0,5 hacia expertos residentes, un router lookahead de rango 8 y cero excepciones de expertos fríos. También se emplea decodificación especulativa DFlash con hasta cuatro tokens de borrador por ronda. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el post-entrenamiento.

## Capacidades

- Generación de texto conversacional (pipeline text-generation, tag conversational).
- Razonamiento de alto nivel: la evaluación usa modo de razonamiento `xhigh`, lo que indica soporte de razonamiento extendido.
- Generación de código: evaluado en HumanEval, HumanEval+, LiveCodeBench v6 y SWE-bench Verified.
- Resolución de tareas de ingeniería de software en entornos agénticos (SWE-bench Verified con harness de agente).
- Razonamiento científico y de sentido común: evaluado en GPQA Diamond y MuSR.
- Seguimiento de instrucciones estrictas: evaluado en IFBench.
- Inferencia on-device con Millie Runtime en escritorio (comando `millie-chat`) y en iOS (ejemplo para iPhone).
- Decodificación especulativa DFlash para acelerar la generación.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.
- Capacidades de visión o audio: no disponible.

## Casos de uso

- Asistente conversacional local en escritorio: el modelo puede ejecutarse con Millie Runtime mediante `millie-chat` en un equipo de sobremesa, ofreciendo generación de texto de alta calidad sin depender de la nube, gracias a su formato GGUF optimizado para inferencia local.
- Asistente en dispositivo móvil (iOS): con el ejemplo de Millie Runtime para iPhone, el modelo permite conversaciones en el dispositivo a velocidades reportadas de 51,1 tokens/s, adecuado para aplicaciones de asistente personal sin conexión.
- Generación y revisión de código en local: con un 96,34% en HumanEval y 89,63% en HumanEval+, el modelo es apto para autocompletado, generación de funciones y revisión de código en entornos de desarrollo con requisitos de privacidad.
- Resolución de incidencias de software en flujos agénticos: su 73,20% en SWE-bench Verified lo hace utilizable en pipelines que resuelven issues de repositorios con un harness de agente, siempre que el entorno de ejecución soporte el modelo.
- Razonamiento científico y técnico: con un 84,85% en GPQA Diamond, puede emplearse en asistencia a investigación, explicación de conceptos avanzados y resolución de problemas de dominio científico en local.
- Seguimiento de instrucciones complejas: su 44,67% en IFBench (por encima del modelo FP8 original) lo hace adecuado para tareas de extracción estructurada y cumplimiento estricto de formatos en aplicaciones de automatización.
- Razonamiento multi-paso con contexto narrativo: con un 64,15% en MuSR, puede apoyar tareas de análisis de documentos largos y razonamiento sobre múltiples entidades, aunque se desconoce la longitud de contexto soportada.

## Benchmarks y rendimiento

| Benchmark | Qwen4-35B-A3B original (FP8) | Millie-Qwen4-35B-A3B-Q4 |
|---|---:|---:|
| GPQA Diamond | 86,36% (171/198) | 84,85% (168/198) |
| IFBench (strict prompt accuracy) | 42,00% (126/300) | 44,67% (134/300) |
| HumanEval | 96,95% (159/164) | 96,34% (158/164) |
| HumanEval+ | 91,46% (150/164) | 89,63% (147/164) |
| LiveCodeBench v6 (pass@1) | 79,91% (843/1055) | 75,73% (799/1055) |
| MuSR (overall accuracy) | 67,20% (508/756) | 64,15% (485/756) |
| SWE-bench Verified (resolved) | 74,60% (373/500) | 73,20% (366/500) |

Configuración de evaluación: suite general con razonamiento `xhigh`, temperatura 1,0, top-p 0,95 y top-k 20. SWE-bench Verified usó un harness de agente separado. Los resultados de Millie reflejan la cuantización publicada con expert-streaming routing activado, 64 expertos residentes por capa, sesgo de enrutamiento de +0,5 hacia expertos residentes, router lookahead de rango 8 y cero excepciones de expertos fríos.

Rendimiento en dispositivo: 51,1 tokens/s de media en un iPhone 18 Pro, con siete prompts cortos y dos semillas de muestreo por prompt (rango individual de 37,3 a 79,1 tokens/s), usando decodificación especulativa DFlash con hasta cuatro tokens de borrador y midiendo tras el primer token.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: el repositorio ocupa 26,4 GB, por lo que se necesita al menos esa cantidad de memoria disponible para cargar los pesos completos; la memoria efectiva puede ser menor con streaming de expertos.
- GPU recomendadas: no disponibles en la información proporcionada.
- Compatibilidad con GPU de consumo: no confirmada; el tamaño de 26,4 GB supera la VRAM de muchas GPU de consumo, aunque el streaming de expertos podría reducir el requisito.
- Opciones de despliegue: Millie Runtime en escritorio (comando `millie-chat`) y en iOS; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 51,1 tokens/s de media en iPhone 18 Pro con decodificación especulativa DFlash; no hay datos para otras plataformas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Millie-Qwen4-35B-A3B-Q4 | 41,4B totales (~3B activos) | No disponible | Apache 2.0 | GGUF (millie-runtime) | Hugging Face, 461 descargas |
| Qwen4-35B-A3B (FP8) | 41,4B totales (~3B activos) | No disponible | Apache 2.0 | FP8 | Referenciado en la model card; disponibilidad no confirmada |
| Alternativas de la misma categoría | No disponible | No disponible | No disponible | No disponible | No disponible |

La única comparación directa disponible es frente al Qwen4-35B-A3B original en FP8, con los resultados de la tabla de benchmarks. No se dispone de datos sobre otros modelos MoE comparables en la información proporcionada.

## Limitaciones y advertencias

- La cuantización Q4_0/Q2 introduce degradación medible frente al FP8 original: LiveCodeBench v6 baja de 79,91% a 75,73% y MuSR de 67,20% a 64,15%.
- Los benchmarks de Millie se obtuvieron con configuración específica de enrutamiento (64 expertos residentes, sesgo +0,5, router lookahead de rango 8); el rendimiento puede variar con otra configuración de runtime.
- No se dispone de información sobre sesgos conocidos, idiomas soportados ni longitud de contexto, lo que limita la evaluación de riesgos en producción.
- Riesgo de alucinación: no cuantificado en la información disponible; como todo modelo generativo, requiere validación en aplicaciones críticas.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del checkpoint original Qwen4-35B-A3B.
- El formato GGUF está orientado a Millie Runtime; la compatibilidad con otros motores de inferencia no está confirmada.
- El modelo está etiquetado como on-device; su despliegue en servidores con motores estándar no está documentado.
- La fecha de creación (2026-12-11) y la referencia a un iPhone 18 Pro indican que parte de los datos de la model card son futuros o no verificables en el momento de la consulta.

## Enlaces

- Hugging Face: https://huggingface.co/llmsforall/Millie-Qwen4-35B-A3B-Q4
- Guía de configuración de Millie-Qwen4 (escritorio): https://github.com/llmsforall/millie-runtime/blob/main/tools/millie2/README.md#millie-qwen4
- Ejemplo de Millie Runtime para iPhone: https://github.com/llmsforall/millie-runtime/blob/main/tools/millie2/apple/tutorial/README.md
