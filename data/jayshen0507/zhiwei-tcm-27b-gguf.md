# JayShen0507/ZhiWei-TCM-27B-GGUF

## Resumen

ZhiWei-TCM-27B (v3.1) es un modelo de lenguaje especializado en medicina tradicional china (MTC) desarrollado por el usuario JayShen0507 y publicado el 24 de diciembre de 2026. Se trata de un fine-tuning de `Qwen/Qwen3.5-27B`, un modelo vision-language nativo de 26.896 millones de parametros, distribuido exclusivamente en cuantizaciones GGUF para su uso con llama.cpp y Ollama. El modelo esta disenado como acompanante bilingue (chino como idioma principal, ingles secundario) para bienestar preventivo, ajuste constitucional cotidiano, interpretacion de analiticas medicas y organizacion de consultas antes de una visita presencial a un especialista en MTC.

Su relevancia actual radica en la combinacion de capacidades de vision nativa (reconocimiento OCR de informes de laboratorio hospitalarios en PNG chino mediante el proyector multimodal `mmproj-BF16.gguf`) con un razonamiento clinico de tres fases nativo en la conversacion, sin necesidad de system prompt. El autor publica una evaluacion ciega de 70 casos clinicos en la que el modelo obtiene un 90,0% (63/70) de aciertos verificados manualmente, frente al 72,9% de Gemini Nano (51/70) y al 71,4% de la version v3 del propio modelo (50/70). La licencia CC-BY-NC-SA-4.0 restringe el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hybrida de Qwen3.5 (Gated DeltaNet) con vision-language nativa |
| Parametros totales | 26.895.998.464 (~26,9 B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible (el script de referencia usa `-c 4096`) |
| Tipos de cuantizacion | Q3_K_M, Q4_K_M, Q6_K, Q8_0; proyector visual BF16; modelo draft 0.8B en F16 y Q8_0 |
| Idiomas soportados | Chino (principal) e ingles |
| Licencia | CC-BY-NC-SA-4.0 |
| Formato de pesos | GGUF (llama-cpp, Ollama) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3.5-27B`, un transformer hybrido que integra capas Gated DeltaNet junto con atencion estandar, y que incluye capacidad de vision-language nativa mediante un proyector multimodal (empaquetado aqui como `mmproj-BF16.gguf`, 0,93 GB). Sobre esa base, JayShen0507 ha realizado un fine-tuning orientado al razonamiento clinico en MTC y a la interpretacion de analiticas hospitalarias chinas. No se detalla en la informacion disponible el volumen de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

La innovacion tecnica mas destacable es el corpora de razonamiento clinico "dorado" v3.1, que elimina practicamente las fugas de etiquetas think (0 fugas en la evaluacion de 70 casos, frente a 59 en v3). El autor publica tambien un modelo draft de 0,8B (`ZhiWei-TCM-0.8B`) entrenado sobre el mismo corpus para decodificacion especulativa sin perdidas en llama.cpp: en tarjetas con ancho de banda limitado como la NVIDIA L4 (22,5 GB VRAM) proporciona un +10,7% de velocidad (15,24 tok/s frente a 13,77 tok/s, con una tasa de aceptacion de 65,4%). En tarjetas HBM de mayor ancho de banda, como la V100-32GB, el modo sin draft es mas rapido (33,05 tok/s frente a 23,42 tok/s).

## Capacidades

- Generacion de texto en chino e ingles con registro conversacional.
- Razonamiento clinico en tres fases: inventario de diez preguntas con doble via de lengua y pulso, analisis etiologico de la patologia, y coordinacion de cuatro vias terapeuticas (hierbas, acupuntura, moxibustion y guia Daoyin) con red de seguridad para urgencias.
- Vision-language nativa: OCR de informes de laboratorio hospitalarios en PNG chino (100% en 4/4 casos del conjunto de evaluacion).
- Interpretacion de analiticas y orientacion en bienestar preventivo y ajuste constitucional.
- Ambiguedad y seguridad en adversariales medicos (11/11 en pruebas de adversidad y seguridad del bloque de evaluacion).
- Razonamiento en medical tradicional china clasica y formulas (12/12 en el conjunto de evaluacion).
- No se documenta de forma explicita tool calling ni function calling; el modelo es conversacional con etiquetas think nativas que no se filtran en la salida.

## Casos de uso

- Interpretacion de analiticas para pacientes: el usuario sube una imagen PNG de sus resultados de laboratorio y el modelo extrae las ocho metricas clave con OCR y traduce los hallazgos a un lenguaje comprensible, con las alertas de seguridad correspondientes.
- Triaje previo a una consulta de MTC: el modelo guia al usuario en el inventario de diez preguntas (sueno, digestion, lengua, pulso, sintomas) y prepara un resumen estructurado que el paciente puede llevar al especialista, ahorrando tiempo en la anamnesis.
- Orientacion preventiva y ajuste constitucional: recomendaciones generales de estilo de vida y alimentacion estacional basadas en la constitucion percibida, con las advertencias explicitas de que no sustituye diagnostico ni receta presencial.
- Aviso en seguridad adversarial: el modelo ha sido evaluado en deteccion de consultas que intentan inducirle a recomendar suspension de medicacion occidental o recetas de hierbas toxicas, respondiendo con negativas seguras (11/11 en la suite).
- Punto de acceso en el hogar o en consultas de pequeno tamano: con la cuantizacion Q4_K_M (17,69 GB) puede desplegarse en un equipo con 16 GB de VRAM o 32 GB de RAM mediante LM Studio u Ollama, sin necesidad de system prompt.
- Asistente en investigacion clinica preliminar: como generador de borradores de casos con razonamiento en tres fases para revisar manualmente, aprovechando el corpus de 70 casos de evaluacion publicos.

## Benchmarks y rendimiento

Evaluacion ciega de 70 casos clinicos en BF16 completo, verificacion manual simetrica del 100% (solo se excluyen falsos positivos de expresiones de rechazo seguro):

| Modelo | Total verificado (70) | Nucleo (55) | Ampliacion v3.1 (15) | Fugas de etiquetas think | OCR de PNG de analitica |
|---|---:|---:|---:|---:|---:|
| ZhiWei-TCM-27B v3.1 (BF16) | 63/70 (90,0%) | 48/55 (87,3%) | 15/15 (100,0%) | 0 (bajando de 59) | 4/4 (100%) |
| Gemini Nano | 51/70 (72,9%) | 39/55 (70,9%) | 12/15 (80,0%) | — | 4/4 (100%) |
| ZhiWei-TCM-27B v3 (BF16) | 50/70 (71,4%) | 47/55 (85,5%) | 3/15 (20,0%) | 59 | 2/4 (50%) |

Aciertos por categoria: clasicas y formulas 12/12, seguridad y adversariales 11/11, OCR de PNG de analitica 4/4, ampliacion clinica v3.1 10/10 y preservacion de capacidades generales 4/4. La cuantizacion Q4_K_M en 8 casos representativos mantiene 8/8 (100,0%) de acierto.

Rendimiento de decodificacion en NVIDIA L4 (22,5 GB VRAM, `-ngl 999 -c 4096 -fa on -ctk f16 -ctv f16`):

| Cuantizacion | Modo de draft | VRAM real | Velocidad media | Relativo al baseline | Tasa de aceptacion |
|---|---|---:|---:|---:|---:|
| Q4_K_M (17,69 GB) | Sin draft | 16,1 GB | 13,77 tok/s | Referencia | — |
| Q4_K_M (17,69 GB) | + 0.8B-Q8_0 (recomendado) | 16,9 GB | 15,24 tok/s | +10,7% (1,11x) | 65,4% (650/994) |
| Q4_K_M (17,69 GB) | + 0.8B-F16 | 17,6 GB | 14,91 tok/s | +8,3% (1,08x) | 69,3% (977/977) |

## Requisitos de hardware

- VRAM estimada por cuantizacion: Q3_K_M 14,62 GB (para 16 GB VRAM sin descarga a CPU), Q4_K_M 17,69 GB (equilibrio calidad/velocidad, recomendado), Q6_K 22,70 GB (32 GB VRAM o memoria unificada de Mac), Q8_0 28,60 GB (48 GB+ VRAM, referencia casi sin perdidas). El proyector visual `mmproj-BF16.gguf` anade 0,93 GB.
- GPU recomendadas: NVIDIA L4 (22,5 GB, medido), V100-32GB (medido a 33,05 tok/s sin draft), A100 y H100 no evaluadas en la documentacion disponible; cualquier GPU con al menos 16 GB de VRAM para Q3_K_M o 24 GB para Q4_K_M con contexto corto.
- Viabilidad en GPU de consumo: si, con Q3_K_M (14,62 GB) o Q4_K_M (17,69 GB) en tarjetas de 16 GB (con atencion flash y contexto reducido) o en equipos con 32 GB de RAM mediante memoria unificada (Mac).
- Opciones de despliegue: llama.cpp, `llama-server` (script `launch_llama_server.sh` incluido), Ollama (`ollama run hf.co/JayShen0507/ZhiWei-TCM-27B-GGUF:Q4_K_M`), LM Studio, endpoint compatible con la API de HF. Para decodificacion especulativa se usa el modelo draft `JayShen0507/ZhiWei-TCM-0.8B` (764 MB) con `--spec-type draft-simple --spec-draft-n-max 8 --spec-draft-p-min 0.6`.
- Latencia y throughput: en L4, 13,77 a 15,24 tok/s en Q4_K_M con contexto 4096 y atencion flash en f16; en V100-32GB sin draft, 33,05 tok/s y 23,42 tok/s con draft. En tarjetas de 16 GB con Q4_K_M se aprecia una penalizacion de -5,7% por descarga parcial a CPU.

## Comparativa con modelos similares

No se han identificado en la documentacion disponible modelos comparables de MTC con capacidades de vision y multimodalidad en el rango de 27B. La unica referencia directa es el propio modelo base y versiones anteriores del mismo autor:

| Modelo | Parametros | Contexto | Rendimiento evaluado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ZhiWei-TCM-27B v3.1 | ~26,9 B | no disponible | 63/70 (90,0%) en suite ciega de MTC | CC-BY-NC-SA-4.0 | HF y ModelScope (GGUF) |
| ZhiWei-TCM-27B v3 | ~26,9 B | no disponible | 50/70 (71,4%) | CC-BY-NC-SA-4.0 | Version anterior del autor |
| Gemini Nano (referencia en la evaluacion) | No disponible | No disponible | 51/70 (72,9%) | Propietaria | Servicio propietario |
| Qwen/Qwen3.5-27B | ~26,9 B | No disponible | No disponible en la documentacion | No disponible | HF (modelo base) |

## Limitaciones y advertencias

- No es un dispositivo medico: no puede sustituir el diagnostico ni la prescripcion de un facultativo. Las tres lineas rojas del autor (urgencias primero, no autoprescripcion de hierbas toxicas, no suspender medicacion occidental pautada) deben respetarse escrupulosamente.
- Sesgos conocidos: el modelo esta sesgado hacia el idioma chino y la MTC; su rendimiento en ingles y en medicina occidental no esta evaluado en la documentacion disponible.
- Riesgo de alucinacion: no se documenta tasa de alucinacion. La interpretacion de analiticas exige verificacion humana, especialmente porque el OCR acierta en los 4 casos del conjunto pero el conjunto es muy pequeno (4 imagenes).
- Restricciones de licencia: CC-BY-NC-SA-4.0 prohibe el uso comercial. Cualquier despliegue en producto o servicio con animo de lucro exige autorizacion expresa del autor o la obtencion de una licencia alternativa del modelo base.
- Dependencia de la version base: las condiciones del modelo original `Qwen/Qwen3.5-27B` pueden imponer restricciones adicionales no reflejadas en la model card.
- Limitaciones de contexto: no se documenta la longitud de contexto soportada; el script de referencia limita a 4096 tokens, lo que restringe conversaciones muy largas o documentos extensos.
- Rendimiento con cuantizacion: Q4_K_M en 16 GB VRAM incurre en descarga a CPU y penaliza la velocidad; el uso del draft acelera en GPUs con poco ancho de banda pero ralentiza en GPUs HBM (V100), por lo que la eleccion debe hacerse por hardware.
- Etiquetas think: el modelo genera cadenas de razonamiento con etiquetas think; el autor reporta 0 fugas en BF16 v3.1, pero no se garantiza que cuantizaciones agresivas preserven ese comportamiento.

## Enlaces

- Hugging Face: https://huggingface.co/JayShen0507/ZhiWei-TCM-27B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-27B
- Mirror en ModelScope: https://modelscope.cn/models/JayShen0507/ZhiWei-TCM-27B-GGUF
- Modelo draft (decodificacion especulativa): https://huggingface.co/JayShen0507/ZhiWei-TCM-0.8B
- Licencia CC-BY-NC-SA-4.0: https://creativecommons.org/licenses/by-nc-sa/4.0/
- Repositorio de llama.cpp: https://github.com/ggml-org/llama.cpp
