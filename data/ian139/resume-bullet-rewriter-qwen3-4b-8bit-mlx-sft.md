# ian139/resume-bullet-rewriter-qwen3-4b-8bit-mlx-sft

## Resumen

El modelo `ian139/resume-bullet-rewriter-qwen3-4b-8bit-mlx-sft` es un ajuste fino supervisado (SFT) del checkpoint cuantizado a 8 bits de Qwen3-4B para Apple Silicon (`mlx-community/Qwen3-4B-8bit`), publicado por el usuario ian139. Su proposito es muy concreto: reescribir las vinetas (bullets) de un curriculum vitae para maximizar la cobertura de palabras clave de sistemas ATS (Applicant Tracking Systems) sin inventar experiencia ni desbordar el numero de paginas del documento. Es, por tanto, un modelo de generacion de texto "grounded" (anclado al contenido original) especializado en una unica tarea.

La relevancia del modelo esta en su relacion coste/rendimiento: segun la model card, consigue un 6,4x de aceleracion frente a un profesor MoE de 26B (113,9 s frente a 723,6 s para 30 curriculums completos), con un 100% de aprobacion en auditoria y cero desbordamientos de pagina. Sobre el modelo base Qwen3-4B-8bit, el ajuste eleva la tasa de verificacion del 44,88% al 96,89% en el conjunto de pruebas Stress-v2 de 150 ofertas.

Arquitectonicamente hereda todo de Qwen3-4B: transformer denso de 4.022.468.096 parametros, cuantizado a 8 bits en formato MLX para ejecucion nativa en Apple Silicon. El repositorio ocupa 4,3 GB y se distribuye bajo licencia Apache 2.0. El autor mantiene ademas una version posterior afinada con GRPO (RL) que alcanza mayor cobertura ATS, pero este checkpoint SFT sigue siendo la opcion mas rapida en una sola pasada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3), cuantizado a 8 bits para MLX |
| Parametros totales | 4.022.468.096 (~4B) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible (heredada de Qwen3-4B; no especificada en la model card) |
| Tipos de cuantizacion | 8 bits (MLX); no se documentan otras variantes en este repo |
| Idiomas soportados | no disponible (la model card no los declara; hereda el multilingueismo de Qwen3) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX), libreria `mlx` |

## Arquitectura y entrenamiento

El modelo parte de `mlx-community/Qwen3-4B-8bit`, es decir, un Qwen3-4B denso convertido a 8 bits para el framework MLX de Apple. Sobre esa base se aplica un ajuste fino supervisado (SFT) orientado a una tarea de reescritura de vinetas de curriculum con restricciones: mantener los terminos tecnicos requeridos, no introducir afirmaciones no respaldadas por el texto original y respetar el espacio disponible en el documento. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO; solo indica que es SFT y que existe una variante posterior afinada con GRPO.

La innovacion practica no esta en la arquitectura sino en el pipeline de evaluacion y en el enfoque "grounded": el modelo se evalua con un auditor (que comprueba que no se inventen afirmaciones) y un verificador, y se mide la compresion consciente del espacio (lineas recuperadas sin perder terminos obligatorios). El resultado declarado es un 81,36% de tasa de acierto en compresion con 96 lineas recuperadas en el conjunto Stress-v2.

## Capacidades

- Generacion de texto conversacional orientada a reescritura de vinetas de curriculum.
- Generacion anclada al contenido (grounded generation): reescribe sin inventar experiencia, segun las metricas de auditoria del autor.
- Compresion consciente del espacio: reduce lineas manteniendo terminos tecnicos obligatorios.
- Optimizacion para ATS: incrementa la cobertura de palabras clave compatibles con sistemas de seguimiento de candidaturas.
- Ejecucion nativa en Apple Silicon mediante MLX, con servidor compatible con `mlx-lm`.
- Capacidades generales de Qwen3-4B heredadas (razonamiento, codigo, multilingue) no estan documentadas ni evaluadas en esta ficha; el ajuste esta especializado y puede degradarlas.
- No se documenta soporte de tool calling, function calling ni modo thinking en la model card.

## Casos de uso

- Reescritura masiva de curriculums en un servicio de empleo: el modelo procesa lotes de 30 curriculums completos en 113,9 s en Apple Silicon, lo que permite ofrecer optimizacion ATS como funcionalidad de autoservicio con latencia p50 de 140,2 ms por peticion.
- Herramienta de escritorio para candidatos en Mac: al ejecutarse con MLX sobre Apple Silicon, puede integrarse en una app local que reescriba el CV sin enviar datos personales a la nube.
- Preprocesado en pipelines de seleccion: generar variantes de vinetas alineadas con la descripcion de una oferta concreta, manteniendo cero desbordamientos de pagina, antes de la revision humana.
- Generacion de variantes por oferta: dada una oferta y un CV, producir bullets reescritos que cubran los terminos requeridos, con auditoria automatica para descartar afirmaciones no respaldadas.
- Backend de bajo coste en comparacion con un profesor grande: sustituir un modelo MoE de 26B por este 4B cuando la latencia importa mas que el ultimo punto porcentual de cobertura (85,32% frente a 86,35%).
- Prototipado e investigacion de tecnicas de grounded generation: el par auditor/verificador y las metricas de compresion publicadas sirven como referencia reproducible para experimentos similares.
- Automatizacion de compresion de CV a una pagina: usar la tasa de compresion del 81,36% para recortar lineas sin perder terminos tecnicos exigidos por la oferta.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (suite Stress-v2 de 150 ofertas, ejecucion local MLX):

| Modelo | Audit pass | Verify pass | Mean reward | Gap closure | Compression hit | Lineas recuperadas | Latencia p50 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Base `Qwen3-4B-8bit` | 77,33% | 44,88% | 0,0159 | 29,79% | 9,32% | 11 | 173,2 ms |
| **SFT (este modelo)** | **100,0%** | **96,89%** | **1,1379** | **88,30%** | **81,36%** | **96** | **140,2 ms** |

Evaluacion ATS real sobre 30 ofertas:

| Variante | Cobertura soportada | Delta vs baseline | Afirmaciones mantenidas/rechazadas | Desbordamientos de pagina | Tiempo |
|---|---:|---:|---:|---:|---:|
| Baseline determinista (OFF) | 83,62% | — | — | 0 | 58,7 s |
| **Qwen3-4B 8-bit SFT (este modelo)** | **85,32%** | **+1,70 pp** | **51 / 32** | **0** | **113,9 s** |
| Profesor MoE 26B | 86,35% | +2,73 pp | 135 / 121 | 0 | 723,6 s |

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repo pesa 4,3 GB en 8 bits; se recomienda al menos 8 GB de memoria unificada en Apple Silicon para inferencia comoda, y 16 GB para margen con contexto largo.
- GPU recomendadas: exclusivamente Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra), dado que el formato es MLX. No es ejecutable directamente en CUDA sin reconversion.
- Cabe en GPU de consumo: si, en cualquier Mac con chip Apple Silicon y 8 GB o mas de memoria unificada.
- Opciones de despliegue: `mlx-lm` (servidor `mlx_lm.server` en el puerto 8080, segun la model card); no se documentan vLLM, llama.cpp, Ollama ni TGI para este checkpoint.
- Latencia y throughput declarados: 140,2 ms p50 por peticion y 113,9 s para 30 curriculums completos en el hardware de referencia del autor (no especificado).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| **Este modelo (SFT)** | 4B (8 bits MLX) | no disponible | 85,32% cobertura ATS, 96,89% verify pass, 113,9 s / 30 CV | Apache 2.0 | Hugging Face, MLX |
| `ian139/resume-bullet-rewriter-qwen3-4b-8bit-mlx-grpo` | 4B (8 bits MLX) | no disponible | 86,69% cobertura ATS (supera al profesor 26B) | Apache 2.0 | Hugging Face, MLX |
| `Qwen3-4B-8bit` (base) | 4B (8 bits MLX) | no disponible | 44,88% verify pass, 9,32% compression hit | Apache 2.0 | Hugging Face, MLX |
| Profesor MoE 26B (referencia del autor) | 26B (MoE) | no disponible | 86,35% cobertura ATS, 723,6 s / 30 CV | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo altamente especializado: su rendimiento fuera de la reescritura de vinetas de curriculum no esta evaluado y puede ser inferior al de Qwen3-4B base.
- Riesgo de alucinacion: aunque la auditoria reporta 100% de aprobacion en el conjunto del autor, se trata de una metrica interna; en produccion conviene mantener verificacion humana o un verificador independiente.
- Sesgos: no se documentan evaluaciones de sesgo; al heredar Qwen3-4B, puede reproducir sesgos de genero, edad o culturales presentes en los datos de origen.
- Idiomas: la model card no declara idiomas soportados; el ajuste parece orientado a ingles (terminologia ATS y ejemplos en ingles), por lo que su uso en castellano no esta validado.
- Contexto: no se especifica la longitud de contexto efectiva de este checkpoint; curriculums y ofertas muy largas podrian truncarse.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantias sobre el rendimiento en dominios distintos al evaluado.
- Dependencia de plataforma: el formato MLX limita el despliegue a Apple Silicon; para CUDA habria que reconvertir los pesos.
- Advertencia de version: el autor recomienda la variante GRPO si prima la cobertura ATS; este checkpoint SFT solo es preferible por velocidad en una sola pasada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ian139/resume-bullet-rewriter-qwen3-4b-8bit-mlx-sft
- Variante GRPO del mismo autor: https://huggingface.co/ian139/resume-bullet-rewriter-qwen3-4b-8bit-mlx-grpo
- Modelo base: https://huggingface.co/mlx-community/Qwen3-4B-8bit
- Repositorio de MLX: https://github.com/ml-explore/mlx
- Libreria mlx-lm: https://github.com/ml-explore/mlx-lm
- Familia Qwen3: https://huggingface.co/Qwen/Qwen3-4B
