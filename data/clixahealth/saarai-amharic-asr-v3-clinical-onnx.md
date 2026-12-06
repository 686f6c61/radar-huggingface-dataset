# clixahealth/saarai-amharic-asr-v3-clinical-onnx

## Resumen

SaarAI Amharic ASR v3 clinical es un modelo de reconocimiento automático del habla (ASR) para amárico especializado en dictado clínico, desarrollado por clixahealth a partir del modelo base SaarAI/Amharic-ASR-v3. El modelo está pensado para el motor de voz offline de la aplicación de escritorio Hakim Click, dirigida a personal sanitario etíope que dicta en amárico con términos médicos en inglés intercalados. Esta versión concreta es un fine-tune exportado a ONNX y cuantizado a int8, lo que reduce el peso del repositorio a 0,9 GB y permite inferencia local sin conexión.

La arquitectura subyacente es un reconocedor CTC (probablemente basado en un encoder tipo transformer/wav2vec2, aunque la model card no lo detalla) que consume características log-mel Kaldi de 80 bins a 16 kHz. El modelo se entrenó con aproximadamente 23 horas de habla clínica sintética generada por TTS con clonación de voz, ruido y eco, más 19 horas de habla real en amárico (FLEURS y un corpus público de lectura) para preservar el rendimiento en habla general. No se utilizaron grabaciones de pacientes reales.

Su relevancia radica en que aborda un nicho poco cubierto: ASR clínico en un idioma de bajos recursos como el amárico, con un formato desplegable en dispositivos de gama baja gracias a la cuantización int8. La licencia CC-BY-4.0 permite uso comercial con atribución, y el modelo se distribuye como un único archivo ONNX con vocabulario CTC separado, lo que simplifica su integración en aplicaciones de escritorio.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Reconocedor CTC (detalle del encoder no disponible; heredado de SaarAI/Amharic-ASR-v3) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (entrada por ventanas de frames; 160 valores por frame tras apilar 2 frames de 80 bins) |
| Tipos de cuantización | int8 (ONNX) |
| Idiomas soportados | amárico (am), con términos médicos en inglés intercalados |
| Licencia | CC-BY-4.0 |
| Formato de pesos | ONNX (`model.int8.onnx`), vocabulario CTC en `tokens.json`, configuración en `config.json` |

## Arquitectura y entrenamiento

El modelo es un reconocedor CTC exportado a ONNX y cuantizado a int8. La entrada es `input_features` con forma [batch, frames, 160], correspondiente a un filtro log-mel Kaldi de 80 bins (ventana de 25 ms, salto de 10 ms), normalizado por bin y con dos frames apilados en 160 valores; la salida es `logits`. La decodificación es CTC greedy. El vocabulario CTC (`tokens.json`) se mantiene sin cambios respecto al modelo base.

El fine-tune se realizó sobre aproximadamente 23 horas de habla clínica sintética en amárico: frases clínicas (historia, exploración, fármacos con dosis, constantes vitales, resultados de laboratorio, derivaciones) escritas específicamente para la tarea y locutadas por un modelo TTS con clonación de voz, con ruido y eco de sala añadidos. A ello se suman unas 19 horas de habla real en amárico (FLEURS y un corpus público de lectura) para evitar degradar el rendimiento en habla general. No se emplearon grabaciones de pacientes. No se detalla si hubo RLHF/DPO ni innovaciones técnicas adicionales más allá de la cuantización int8 y el empaquetado ONNX.

## Capacidades

- Reconocimiento de voz en amárico en modo offline, sin dependencia de servicios en la nube.
- Transcripción de dictado clínico: historia clínica, exploración, fármacos y dosis, constantes vitales, resultados de laboratorio y derivaciones.
- Manejo de términos médicos en inglés intercalados en el habla amárica.
- Decodificación CTC greedy con salida de logits y vocabulario CTC externo.
- Robustez añadida frente a ruido y eco de sala (entrenado con estas perturbaciones).
- No se documentan capacidades de tool calling, agentes, visión ni audio más allá del ASR.

## Casos de uso

- Dictado clínico en consulta: el médico dicta en amárico la historia o la exploración y el modelo transcribe localmente en el portátil, sin enviar datos a la nube, gracias al formato ONNX int8 y al funcionamiento offline.
- Registro de constantes vitales y resultados de laboratorio: el modelo está entrenado con frases de este tipo, por lo que puede convertir dictados numéricos y de unidades en texto estructurado para el historial.
- Prescripción por voz: dictado de fármacos con dosis en amárico con términos en inglés, adecuado por el entrenamiento específico en este dominio.
- Derivaciones y notas de referencia: transcripción de notas de derivación dictadas, con el vocabulario clínico cubierto por el fine-tune.
- Aplicación de escritorio en entornos con conectividad limitada: al ser un motor offline de 0,9 GB, puede desplegarse en equipos de gama baja en centros sanitarios sin internet estable.
- Integración en pipelines de documentación clínica: el ONNX puede ejecutarse con ONNX Runtime en servidores o dispositivos para preprocesar audio y generar borradores de notas que luego se revisan.
- Evaluación de habla general en amárico: aunque su foco es clínico, conserva un rendimiento razonable en habla pública (24,5 % WER en 30 clips reales), útil para transcripción general de bajo coste.

## Benchmarks y rendimiento

Resultados publicados en la model card (word error rate, int8, CTC greedy):

| Conjunto de prueba | Modelo base | Este modelo |
|---|---|---|
| Frases clínicas, TTS no visto en entrenamiento | 22,1 % | 10,9 % |
| Las mismas con ruido y eco | 28,5 % | 14,8 % |
| 30 clips reales públicos en amárico | 26,2 % | 24,5 % |

Las pruebas clínicas son sobre habla sintética; no se han medido resultados en grabaciones clínicas reales.

## Requisitos de hardware

- VRAM estimada: no disponible con precisión; el archivo int8 ocupa 0,9 GB en disco y el modelo es pequeño (tamaño de parámetros no publicado), por lo que cabe holgadamente en GPUs de consumo.
- GPU recomendadas: cualquier GPU con al menos unos pocos GB de VRAM; también es viable en CPU.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier RTX o equivalente; el formato int8 y ONNX favorecen la ejecución en CPU.
- Opciones de despliegue: ONNX Runtime (recomendado por el formato), con soporte de ejecución en CPU y GPU; no se documenta compatibilidad con vLLM, llama.cpp o TGI (no aplicables a un ASR CTC de este tipo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (SaarAI Amharic ASR v3 clinical int8 ONNX) | no disponible | no disponible | WER 10,9 % (clínico sintético), 24,5 % (real público) | CC-BY-4.0 | Hugging Face, ONNX int8 |
| SaarAI/Amharic-ASR-v3 (base) | no disponible | no disponible | WER 22,1 % (clínico sintético), 26,2 % (real público) | CC-BY-4.0 | Hugging Face |
| Alternativas ASR en amárico (p. ej. whisper fine-tunes) | no disponible | no disponible | no disponible | variable | Hugging Face |

No se dispone de datos suficientes para comparar con otras alternativas de ASR en amárico más allá del modelo base.

## Limitaciones y advertencias

- Los resultados clínicos se han medido solo sobre habla sintética generada por TTS; el rendimiento en grabaciones clínicas reales no está medido y podría degradarse.
- Riesgo de alucinación y errores de transcripción en términos médicos, dosis o cifras, con implicaciones de seguridad clínica; se recomienda revisión humana.
- Sesgos potenciales derivados de los datos TTS y de los corpus públicos de lectura, que pueden no representar todos los acentos o registros del amárico.
- Soporte limitado a amárico (con términos en inglés); no es multilingüe general.
- Licencia CC-BY-4.0: permite uso comercial con atribución; es obligatorio citar y acreditar el modelo base SaarAI/Amharic-ASR-v3.
- El vocabulario CTC y el preprocesado deben coincidir exactamente con los del modelo base (16 kHz mono, log-mel Kaldi de 80 bins, apilado de 2 frames); cualquier desviación degradará la transcripción.
- No se documentan requisitos de latencia ni límites de longitud de audio; conviene trocear el audio en ventanas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/clixahealth/saarai-amharic-asr-v3-clinical-onnx
- Modelo base: https://huggingface.co/SaarAI/Amharic-ASR-v3
- Corpus FLEURS (mencionado en el entrenamiento): no disponible enlace directo en la información proporcionada
- Paper, blog o demo adicionales: no disponibles en la información proporcionada
