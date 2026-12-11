# ego-ai/Gemma-4-31b-Persona-Voice-GGUF

## Resumen

Gemma-4-31b-Persona-Voice-GGUF es la distribucion en formato GGUF del fine-tune Gemma-4-31b-Persona-Voice, desarrollado por ego-ai sobre la base google/gemma-4-31B-it. El modelo esta especializado en conversaciones telefonicas y actua como el componente de generacion de lenguaje dentro de open-cascade, el motor de llamadas voz-a-voz de codigo abierto del mismo autor. Esta version GGUF esta pensada para su uso con llama.cpp, LM Studio y Ollama, lo que permite desplegar el modelo en infraestructura local sin depender de APIs externas.

El modelo cuenta con 30.697.345.596 parametros (aproximadamente 30,7 mil millones) y se distribuye bajo licencia Apache-2.0. La model card reporta que, en una prueba ciega con 21 personas, el sistema completo de open-cascade fue preferido frente a GPT-Live por 12 votos contra 6 (3 empates), y que un juez automatico prefirio las respuestas de este fine-tune sobre GPT-Live en el 72% de los casos (77 respuestas, 10 llamadas) y sobre la base Gemma 4 31B en el 68% (193 respuestas).

La relevancia actual del modelo radica en su enfoque practico: no se presenta como un modelo generalista, sino como un componente afinado especificamente para el turno conversacional telefonico, con cuantizaciones optimizadas (Q4_K_M en 18,7 GB) que caben en GPUs de consumo de 24 GB. El repositorio ocupa 115,1 GB e incluye cinco builds GGUF con metricas de fidelidad respecto a BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de google/gemma-4-31B-it; detalles de atencion no disponibles) |
| Parametros totales | 30.697.345.596 (~30,7 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la model card; el ejemplo de despliegue usa `-c 16384` |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, IQ4_XS (y BF16 de referencia) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo es un fine-tune de google/gemma-4-31B-it, por lo que hereda la arquitectura transformer del modelo base de Gemma 4. La model card no detalla la composicion del dataset de ajuste fino, el numero de tokens empleados ni si se aplicaron tecnicas de RLHF o DPO. Si se explicita que el modelo fue ajustado con el modo de razonamiento desactivado ("thinking off"), y el ejemplo de despliegue recomienda `--jinja --reasoning off` para usar la plantilla de chat propia del modelo sin etiquetas think.

La innovacion tecnica principal no reside en la arquitectura sino en el proceso de cuantizacion documentado: los builds GGUF se generaron con llama.cpp (commit `d4adfb47`), convirtiendo primero a BF16 con `convert_hf_to_gguf.py` y aplicando despues `llama-quantize`. Salvo Q8_0, todas las cuantizaciones usan una importance matrix construida con WikiText-2 (128 x 512 tokens) y 32 prompts de llamada. La model card publica metricas de fidelidad frente a BF16 (coincidencia top-1 y divergencia KL) medidas sobre 32 prompts de llamada, con log-probabilidades top-20 en 90 posiciones.

## Capacidades

- Generacion de texto conversacional orientada a llamadas telefonicas y agentes de voz.
- Respuestas de turno corto adecuadas para interaccion hablada en tiempo real.
- Integracion con motores de texto-a-voz y voz-a-texto mediante el pipeline open-cascade (Deepgram STT y voces Cartesia en la configuracion de referencia).
- Compatibilidad con clientes OpenAI-compatible a traves de llama-server (`/v1`), incluyendo tool calling segun el soporte del modelo base (no confirmado explicitamente en la model card).
- Plantilla de chat propia con soporte de modo razonamiento, aunque el modelo fue ajustado con thinking desactivado.
- Capacidades multilingues limitadas al ingles segun el campo `language: [en]`.
- No se documentan capacidades de vision, audio nativo ni matemáticas avanzadas.

## Casos de uso

- Agentes telefonicos de atencion al cliente: el modelo gestiona conversaciones multi-turno en ingles con respuestas breves y naturales, integrado en open-cascade con STT y TTS para llamadas reales.
- Recepcionista virtual para pequenos negocios: se configura un prompt que define la persona y el modelo responde llamadas entrantes, derivando o recogiendo informacion segun el guion.
- Encuestas y sondeos telefonicos automatizados: el ajuste conversacional permite mantener el hilo de una entrevista estructurada sin respuestas excesivamente largas.
- Pruebas de concepto de voz-a-voz autoalojadas: al caber Q4_K_M en 20,6 GiB de VRAM a 16k de contexto, permite montar un laboratorio completo en una unica GPU de 24 GB.
- Evaluacion comparativa de modelos conversacionales: el autor publica metodologia de juicio ciego y juicio automatico, reutilizable para comparar variantes de persona o de cuantizacion.
- Integracion en pipelines de investigacion sobre interaccion hablada: el formato GGUF y la compatibilidad con llama.cpp facilitan reproducir experimentos sin infraestructura propietaria.
- Despliegue en local para demos y formacion: LM Studio y Ollama permiten cargar el modelo en estaciones de trabajo sin configuracion de servidores.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks academicos (MMLU, HumanEval, GSM8K u otros). Los datos disponibles son metricas de fidelidad de cuantizacion y de rendimiento de decodificacion, medidas en una RTX PRO 6000 Blackwell de 96 GB con un unico stream de 256 tokens:

| Build | Tamano | Top-1 igual que BF16 | KL | Decodificacion (tok/s) | Memoria GPU (llama-server) |
|---|---:|---:|---:|---:|---:|
| Q8_0 | 32,6 GB | 100% | 0,0002 | 41,1 | 33,0 GiB a 8k |
| Q6_K | 25,2 GB | 97,8% | <0,001 | 50,9 | 26,1 GiB a 8k |
| Q5_K_M | 21,8 GB | 95,6% | <0,001 | 57,0 | 23,0 GiB a 8k |
| Q4_K_M | 18,7 GB | 98,9% | 0,012 | 63,7 | 20,6 GiB a 16k |
| IQ4_XS | 16,7 GB | 92,2% | 0,012 | 71,8 | 18,8 GiB a 16k |

Ademas, la model card reporta dos evaluaciones comparativas del sistema completo: preferencia humana de 12 a 6 frente a GPT-Live en una prueba ciega con 21 personas, y preferencia de un juez automatico del 72% sobre GPT-Live (77 respuestas, 10 llamadas) y del 68% sobre la base Gemma 4 31B (193 respuestas).

## Requisitos de hardware

- VRAM estimada: entre 18,8 GiB (IQ4_XS a 16k) y 33,0 GiB (Q8_0 a 8k) segun build y contexto.
- GPU recomendadas: RTX PRO 6000 Blackwell (mediciones del autor), A100 40 GB o H100 para Q8_0 con contexto amplio.
- GPU de consumo: Q4_K_M (20,6 GiB a 16k) cabe en una RTX 4090 de 24 GB; IQ4_XS (18,8 GiB) deja mas margen.
- Opciones de despliegue: llama.cpp (llama-server), LM Studio y Ollama; el autor proporciona el comando exacto con `--jinja --reasoning off -ngl 999 -fa on`.
- Throughput: 41,1 tok/s con Q8_0 hasta 71,8 tok/s con IQ4_XS en decodificacion de un stream.
- Latencia: no se publican mediciones de latencia extremo a extremo; el modelo esta pensado para integrarse en un bucle de llamada con STT y TTS.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-31b-Persona-Voice (este) | ~30,7 B | no disponible | Llamadas telefonicas en ingles | Apache-2.0 | GGUF en HF, open-cascade |
| google/gemma-4-31B-it | ~30,7 B | no disponible | Uso general | Apache-2.0 (segun la model card) | HF |
| GPT-Live (gpt-live-1) | no disponible | no disponible | Conversacion de voz propietaria | Propietaria | API de OpenAI |

La comparacion con GPT-Live se limita a las preferencias reportadas por el autor; no hay datos publicos de parametros ni de contexto de ese modelo. Frente a la base Gemma 4 31B, la diferencia es el ajuste fino conversacional y el empaquetado GGUF optimizado.

## Limitaciones y advertencias

- El modelo solo declara soporte de ingles; no se garantiza calidad en castellano ni en otros idiomas.
- No se documentan sesgos especificos, pero al derivar de un modelo generalista es probable que herede sesgos del corpus original.
- Riesgo de alucinacion en respuestas conversacionales, especialmente si el prompt de persona no acota el dominio.
- La model card advierte que las llamadas de la pagina de prueba se graban y se conservan (audio, palabras y tiempos); conviene revisar la privacidad antes de usar el servicio publico.
- La voz por defecto de open-cascade (Breeze) es de investigacion y no comercial; para uso comercial se debe seleccionar una voz Apache-2.0 como `aiden`.
- El modelo fue ajustado con thinking desactivado; activar el razonamiento puede degradar la calidad respecto a la configuracion prevista.
- Las metricas de preferencia proceden del propio autor y no han sido replicadas de forma independiente.
- El repositorio GGUF ocupa 115,1 GB, lo que exige espacio de almacenamiento considerable aunque solo se descargue un build.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ego-ai/Gemma-4-31b-Persona-Voice-GGUF
- Modelo base (fine-tune): https://huggingface.co/ego-ai/Gemma-4-31b-Persona-Voice
- Modelo original: https://huggingface.co/google/gemma-4-31B-it
- Motor open-cascade: https://github.com/egotv/open-cascade
- Demo en navegador: https://47-131-235-61.sslip.io/
- Conexion de cliente propio: https://47-131-235-61.sslip.io/#connect
