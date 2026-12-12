# Docglasses-AI/gemma-4-e2b-tamil-triage-soap-qat-gguf

## Resumen

Gemma-4-E2B Tamil Triage SOAP es un checkpoint de investigación publicado por Docglasses-AI sobre el modelo base google/gemma-4-E2B-it-qat-q4_0-unquantized de Google. Consiste en un ajuste fino mediante LoRA (rango 32) seguido de DPO, especializado en la acogida clínica en tamil y tanglish (tamil romanizado). El modelo cubre cuatro tareas encadenadas: formular la siguiente pregunta de triaje con su intención etiquetada, mantener el estado del diálogo en JSON, decidir una disposición clínica y redactar una nota SOAP fundamentada en hechos declarados.

El modelo se distribuye en dos formatos: un GGUF base cuantizado a Q4_0 con embeddings Q6_K (3,35 GB) más un adaptador LoRA en GGUF f16 de 97 MB para llama.cpp, y el mismo adaptador en formato PEFT para transformers. Con 4.628.569.635 parámetros totales y un contexto de 4096 tokens configurado en los ejemplos de despliegue, está pensado para ejecutarse en hardware modesto: aproximadamente 0,5 s por pregunta de triaje y 1,6 s por nota SOAP en una NVIDIA L4.

Su relevancia radica en demostrar un pipeline completo de ajuste (SFT, DPO y comparación con GRPO) sobre un modelo QAT pequeño para una lengua de bajos recursos como el tamil, con métricas automáticas por etapa. El autor advierte de forma explícita que no es un dispositivo médico, que los datos son sintéticos o evaluados por IA y que ningún clínico ha revisado las reglas de triaje ni las salidas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma-4-E2B), ajuste fino LoRA + DPO |
| Parametros totales | 4.628.569.635 |
| Parametros activos | no disponible |
| Longitud de contexto | 4096 tokens (configurado en los ejemplos de llama.cpp) |
| Tipos de cuantizacion | Q4_0 con embeddings Q6_K (GGUF); adaptador LoRA en f16; adaptador PEFT en safetensors |
| Idiomas soportados | tamil (ta), ingles (en); incluye tanglish (tamil romanizado) |
| Licencia | gemma |
| Formato de pesos | GGUF (llama.cpp), safetensors (PEFT) |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-E2B-it-qat-q4_0-unquantized, un Gemma-4 de 4,6 mil millones de parametros entrenado con quantizacion-aware training (QAT) para el formato Q4_0. Sobre esa base se aplica un adaptador LoRA de rango 32, primero con un ajuste supervisado (SFT) y despues con DPO (Direct Preference Optimization). El autor tambien entreno una variante con GRPO, pero publico el checkpoint DPO porque, aunque las puntuaciones medias son practicamente identicas, GRPO fallaba mas en casos de banderas rojas y de informacion escasa, derivandolos a disposiciones de menor urgencia que la necesaria.

Los datos de entrenamiento y evaluacion son sinteticos o juzgados por una IA (Gemini), sin revision clinica humana. La evaluacion se hizo sobre dos conjuntos de test retenidos: 123 dialogos con motivos de consulta vistos en entrenamiento y 131 con motivos nunca vistos, con unas 1.600 filas de tarea puntuadas por conjunto y decodificacion codiciosa. El adaptador GGUF se carga en llama.cpp mediante `--lora` junto al GGUF base, sin necesidad de fusionar pesos.

## Capacidades

- Generacion de la siguiente pregunta de triaje en tamil o tanglish, con etiqueta de intencion (por ejemplo `onset`, `severity`, `red_flag_screen`).
- Seguimiento del estado del dialogo en JSON: sintomas presentes y ausentes, y banderas rojas confirmadas.
- Eleccion de disposicion entre cinco clases: `clarify_redirect`, `home_care`, `schedule_visit`, `same_day_visit` y `emergency_now`, con lista de banderas rojas y mensaje al paciente.
- Redaccion de notas SOAP (S:/O:/A:/P:) fundamentadas, usando solo hechos declarados y escribiendo "not stated" cuando falta informacion.
- Comprension de consultas en tamil, tanglish e ingles como entrada para la nota SOAP.
- Modo de razonamiento desactivable mediante `enable_thinking` en la plantilla de chat; los ejemplos recomiendan thinking off y temperatura 0.
- Sin soporte documentado de tool calling, function calling ni vision en la informacion disponible.

## Casos de uso

- Investigacion en triaje clinico multilingue: el modelo sirve como banco de pruebas para estudiar como un LLM pequeno con QAT gestiona la formulacion secuencial de preguntas y la deteccion de banderas rojas en tamil, con metricas automaticas reproducibles por etapa de entrenamiento.
- Prototipado de asistentes de acogida en tamil: con 0,5 s por pregunta en una L4, permite iterar rapidamente sobre disenos de conversacion de intake antes de validarlos con clinicos.
- Generacion de notas SOAP para evaluacion de pipelines: el modelo produce las cuatro secciones S/O/A/P de forma consistente (100% en el checkpoint DPO) y puede usarse para comparar estrategias de fundamentacion y deteccion de hechos no declarados.
- Extraccion de estado de dialogo en JSON: util para construir y testear capas de gestion de estado conversacional que consuman sintomas y banderas rojas de forma estructurada.
- Evaluacion de tecnicas de alineacion: la comparacion SFT, DPO y GRPO documentada en el informe de entrenamiento sirve como caso de estudio para investigar el equilibrio entre puntuacion media y seguridad en dominios sensibles.
- Despliegue en hardware limitado: al caber en un GGUF Q4_0 de 3,35 GB mas un adaptador de 97 MB, permite experimentar en una unica GPU de gama media o incluso en CPU (unas 10 veces mas lento) con llama.cpp.
- Normalizacion de tanglish a texto clinico estructurado: el modelo acepta tamil romanizado y lo procesa en las mismas tareas, lo que resulta util para investigar el tratamiento de variantes informales en lenguas de bajos recursos.

## Benchmarks y rendimiento

Resultados del autor sobre dos conjuntos retenidos (vistos / no vistos), decodificacion codiciosa. Las celdas comparan base QAT sin ajuste, SFT, DPO (publicado) y GRPO.

| Metrica | Base | SFT | DPO (publicado) | GRPO |
|---|---|---|---|---|
| Puntuacion global de tarea (media de cuatro tareas) | 0,34 / 0,34 | 0,77 / 0,69 | 0,79 / 0,75 | 0,79 / 0,74 |
| Coincidencia exacta de disposicion | 25% / 40% | 76% / 61% | 66% / 48% | 69% / 64% |
| Coincidencia de intencion de la siguiente pregunta | 0% / 0% | 61% / 61% | 60% / 58% | 63% / 64% |
| Nota SOAP con las cuatro secciones (S/O/A/P) | 0% / 0% | 91% / 96% | 100% / 100% | 100% / 100% |
| Calidad de la nota SOAP | 0,26 / 0,24 | 0,84 / 0,77 | 0,86 / 0,80 | 0,86 / 0,79 |
| Calidad de la siguiente pregunta | 0,70 / 0,69 | 0,90 / 0,88 | 0,92 / 0,91 | 0,94 / 0,93 |
| Puntuacion del estado del dialogo | 0,40 / 0,44 | 0,67 / 0,53 | 0,65 / 0,55 | 0,67 / 0,54 |

Latencia medida por el autor en una NVIDIA L4: aproximadamente 0,5 s por pregunta de triaje y 1,6 s por nota SOAP; en CPU sola, unas 10 veces mas lenta. Estas puntuaciones son recompensas automaticas de tarea sobre dialogos sinteticos, no precision clinica.

## Requisitos de hardware

- VRAM estimada: el GGUF Q4_0 ocupa 3,35 GB y el adaptador LoRA 97 MB; con contexto de 4096 tokens y cache KV, el consumo total se situa en torno a 4-6 GB, aunque el autor no publica la cifra exacta.
- GPU recomendadas: NVIDIA L4 (referencia de latencia del autor); cualquier GPU con al menos 6-8 GB de VRAM deberia poder ejecutar el GGUF a 4 bits.
- GPU de consumo: cabe en tarjetas consumer de gama media con 8 GB o mas (por ejemplo, series RTX 3060/4060 en adelante), aunque no se han publicado mediciones especificas.
- Despliegue: llama.cpp mediante `llama-server` con `--lora`, `--jinja`, `-c 4096` y `-ngl 99`; alternativa con transformers + PEFT cargando la base en bfloat16 con el subdirectorio `adapter`.
- CPU: viable pero aproximadamente 10 veces mas lento que en L4 segun el autor.
- Throughput: no disponible mas alla de las latencias por tarea indicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-E2B Tamil Triage SOAP (este) | 4,63 B | 4096 (configurado) | LoRA + DPO sobre Gemma-4 QAT, tamil/tanglish clinico | gemma | GGUF + PEFT en Hugging Face |
| google/gemma-4-E2B-it-qat-q4_0-unquantized (base) | 4,63 B | no disponible | Modelo generalista instructivo con QAT | gemma | Hugging Face |
| Alternativas de triaje clinico en tamil | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de modelos comparables en la informacion proporcionada; la unica comparacion cuantitativa publicada es la del propio autor entre las etapas base, SFT, DPO y GRPO.

## Limitaciones y advertencias

- No es un dispositivo medico: el autor prohibe explicitamente su uso en atencion a pacientes.
- Datos de entrenamiento y evaluacion sinteticos o juzgados por una IA (Gemini); ningun clinico ha revisado las reglas de triaje ni las salidas.
- Las metricas publicadas son recompensas automaticas sobre dialogos sinteticos, no precision clinica.
- Riesgo de alucinacion en las notas SOAP: aunque el modelo esta disenado para escribir "not stated" ante hechos no declarados, no hay garantia de fundamentacion total.
- El checkpoint DPO baja en coincidencia exacta de disposicion respecto a SFT (66%/48% frente a 76%/61%), aunque el autor lo elige por fallar menos en banderas rojas.
- Cobertura limitada a tamil, tanglish e ingles; no hay datos sobre otros idiomas.
- Contexto configurado de 4096 tokens en los ejemplos; conversaciones mas largas requeririan truncado o estrategias de resumen.
- Licencia Gemma: el uso comercial esta sujeto a los terminos de la licencia de Google, que deben revisarse antes de cualquier despliegue.
- Sin soporte documentado de tool calling ni agentes multi-paso; el uso previsto es la generacion de texto estructurado en las cuatro tareas descritas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Docglasses-AI/gemma-4-e2b-tamil-triage-soap-qat-gguf
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it-qat-q4_0-unquantized
- Informe de entrenamiento completo (PDF incluido en el repositorio): Tamil_Triage_SOAP_Training_Report.pdf
- llama.cpp: https://github.com/ggml-org/llama.cpp
- PEFT: https://github.com/huggingface/peft
