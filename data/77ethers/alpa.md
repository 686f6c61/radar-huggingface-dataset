# 77ethers/alpa

## Resumen

Alpa (अल्प, "pequeño" en sánscrito) es un modelo de síntesis de voz (text-to-speech) para sánscrito desarrollado por el usuario 77ethers. Se trata de un fine-tuning del modelo inglés n4ze3m/tiny-voca, un TTS de arquitectura ligera con 4,5 millones de parámetros y un peso de solo 18 MB en formato ONNX, diseñado para ejecutarse en el navegador. La propuesta central del autor es demostrar que es posible adaptar un modelo de voz inglés a un idioma con fonética compleja como el sánscrito editando manualmente dos tablas de fonemas y entrenando durante unas pocas horas en una CPU de cuatro núcleos, sin usar GPU en ningún momento.

La versión actual, v0.2, incorpora dos voces (masculina y femenina) entrenadas sobre 9,8 horas de audio del dataset ai4bharat/Rasa, con un total de 3 horas y 39 minutos de entrenamiento en CPU. El modelo reporta una tasa de fonemas mal leídos del 3,1%, comparable al 3,3% de las grabaciones humanas de referencia, y una velocidad de inferencia en navegador unas 12 veces superior al tiempo real en un solo hilo. Es, por tanto, un proyecto de investigación aplicada orientado a la preservación y accesibilidad del sánscrito hablado más que un modelo de producción a gran escala.

Su relevancia radica en la extrema eficiencia: un modelo de 18 MB que cabe en cualquier dispositivo y se ejecuta en el navegador sin infraestructura de servidor, con una calidad fonética validada tanto por un oyente humano como por un reconocedor automático. No obstante, se trata de una vista previa temprana con limitaciones explícitas documentadas por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TTS neuronal ligera (derivada de n4ze3m/tiny-voca; detalles internos no disponibles) |
| Parametros totales | 4,5 millones |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | ONNX (formato exportado); otras cuantizaciones no disponibles |
| Idiomas soportados | Sánscrito (sa) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (onnx/alpa-v0.1.1.onnx), PyTorch (.pt: alpa-v0.1-preview.pt) |

## Arquitectura y entrenamiento

Alpa parte de tiny-voca, un modelo TTS inglés de arquitectura ligera basado en generación de voz a partir de pulsos con pitch y ruido, del que hereda el generador de sonido. El fine-tuning a sánscrito se realizó en dos fases: primero una adaptación de las tablas de fonemas editadas manualmente para cubrir el repertorio fonético del sánscrito (incluyendo oclusivas retroflejas, aspiradas y sibilantes), y después un entrenamiento sobre 9,8 horas de audio del dataset ai4bharat/Rasa (7,1 horas de voz masculina y 2,7 horas de voz femenina). Todo el entrenamiento se ejecutó en una CPU de cuatro núcleos: 100 minutos para la v0.1.1 y 3 horas y 39 minutos para la v0.2, sin uso de GPU.

Una innovación técnica destacable es la corrección del generador de sonido introducida en la v0.1.1: el modelo original construía el ruido, la respiración y las explosiones a partir de los mismos pulsos con pitch que las vocales, lo que producía un zumbido metálico en sibilantes como श, ष y क्ष. La corrección aplica un límite de frecuencia por tipo de sonido: las sibilantes y च son ruido puro, las oclusivas, ज y ह conservan la voz solo por debajo de 1 kHz, y las vocales hasta 4,5 kHz, imitando el comportamiento de la voz humana real. También se restauraron los niveles de resonancia de las vocales y se añadieron ajustes de estabilidad de pitch y reducción de susurro. No se documenta el uso de RLHF ni DPO.

## Capacidades

- Síntesis de voz (TTS) en sánscrito a partir de texto en escritura devanagari.
- Dos voces entrenadas: masculina y femenina.
- Manejo de fonética sánscrita compleja: oclusivas retroflejas (ट, ड), aspiradas, sibilantes (श, ष, स) y visarga.
- Ejecución en navegador mediante ONNX, con inferencia en un solo hilo.
- Velocidad de inferencia aproximada de 12 veces el tiempo real en una pestaña de navegador.
- Lectura de verso como texto plano (no canta ni recita con entonación métrica).
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso (no es un modelo de lenguaje).
- Capacidad multilingüe: únicamente sánscrito.

## Casos de uso

- Lectura de textos sánscritos clásicos: el modelo puede convertir pasajes en devanagari (por ejemplo, versos del Bhagavad Gita) en audio inteligible, adecuado para estudiantes que necesitan una referencia de pronunciación.
- Herramientas educativas de sánscrito: integrado en aplicaciones web o extensiones de navegador, permite escuchar palabras y frases con pronunciación fonéticamente precisa sin depender de un servidor, gracias a sus 18 MB y su ejecución ONNX.
- Accesibilidad para personas con discapacidad visual: lectura en voz alta de textos sánscritos en dispositivos de bajos recursos, ya que el modelo cabe en cualquier navegador y no requiere GPU.
- Preservación lingüística: generación de audio de referencia para documentación y archivo de la pronunciación sánscrita, con una tasa de error fonético del 3,1%, cercana a la de grabaciones humanas (3,3%).
- Aplicaciones offline en dispositivos embebidos: al ser un modelo de 18 MB en ONNX, puede desplegarse en entornos sin conexión o con recursos limitados para síntesis de voz en sánscrito.
- Investigación en adaptación de TTS entre idiomas: sirve como caso de estudio reproducible (el informe técnico incluye instrucciones para replicar el proceso en otros idiomas) para adaptar modelos de voz ingleses a lenguas con inventarios fonéticos distintos usando solo CPU.

## Benchmarks y rendimiento

| Metrica | Alpa v0.2 | Referencia |
|---|---|---|
| Fonemas mal leídos (global) | 3,1% | 3,3% (grabaciones humanas) |
| Fonemas mal leídos, voz masculina | 3,2% (v0.1.1: 3,0%) | — |
| ट intervocálica correcta, voz masculina | 21 de 21 casos | 18 de 21 en v0.1.1 |
| ट intervocálica correcta, voz femenina | 94% | 76% antes del reentrenamiento |
| Visarga femenina (nivel bajo la vocal) | 2,0 dB | 2,1 dB en grabaciones; 4,7 dB antes |
| Velocidad en navegador (1 hilo) | ~12x tiempo real | — |
| Tiempo de entrenamiento total (CPU 4 núcleos) | 3 h 39 min | — |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, al no tratarse de un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el modelo (18 MB) se ejecuta en CPU.
- GPU recomendadas: ninguna necesaria; el entrenamiento y la inferencia se realizaron íntegramente en CPU.
- Cabe en cualquier GPU de consumo e incluso en dispositivos sin GPU; el despliegue principal es el navegador vía ONNX.
- Opciones de despliegue: ONNX Runtime (navegador o servidor), PyTorch para los pesos .pt; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplicables a TTS).
- Latencia y throughput: aproximadamente 12 veces más rápido que el tiempo real en una pestaña de navegador con un solo hilo.

## Comparativa con modelos similares

| Modelo | Parametros | Idioma | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Alpa (77ethers) | 4,5 M | Sánscrito | Apache 2.0 | ONNX, PyTorch | 18 MB, ejecución en navegador, entrenado en CPU |
| tiny-voca (n4ze3m) | No disponible | Inglés | No disponible en la información | No disponible | Modelo base del que deriva Alpa |
| Otros TTS multilingües (p. ej. Coqui XTTS, MMS-TTS) | No disponible en la información | Múltiples | Varía | Varía | No se dispone de datos comparativos en la información proporcionada |

No se dispone de datos de benchmarks comparativos con alternativas en la información proporcionada.

## Limitaciones y advertencias

- Vista previa temprana (v0.2): el autor la califica explícitamente como early preview, validada por un solo oyente y un reconocedor automático.
- Sesgos de voz: solo hay dos voces (masculina y femenina) entrenadas sobre un único dataset (ai4bharat/Rasa); no se cubren variedades dialectales ni registros de entonación.
- Riesgo de errores fonéticos: aunque la tasa global es del 3,1%, el autor señala que una línea de frases cortas se reconoce peor en la v0.2, y la voz masculina empeoró ligeramente respecto a la v0.1.1 (3,2% frente a 3,0%).
- El modelo lee el verso como texto plano; no canta ni aplica entonación métrica, lo que puede no ser adecuado para recitación formal.
- Limitación de idioma: solo sánscrito; no admite otros idiomas ni transliteraciones no documentadas.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías sobre la calidad en producción; se recomienda validación adicional.
- El modelo hereda el generador de sonido de tiny-voca; aunque la v0.1.1 corrigió el zumbido en sibilantes, persisten ajustes manuales de frecuencia que podrían afectar a fonemas no documentados.
- No es un modelo de lenguaje: no genera texto, no razona ni soporta herramientas; su único cometido es la síntesis de voz.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/77ethers/alpa
- Informe técnico: https://alpa.blog/report
- Modelo base: https://huggingface.co/n4ze3m/tiny-voca
- Dataset: https://huggingface.co/datasets/ai4bharat/Rasa
- Muestras de audio: https://huggingface.co/77ethers/alpa/resolve/main/samples/1_gita_1_1.wav (y resto de muestras referenciadas en la model card)
- Pesos ONNX: https://huggingface.co/77ethers/alpa/resolve/main/onnx/alpa-v0.1.1.onnx
- Pesos PyTorch: https://huggingface.co/77ethers/alpa/resolve/main/alpa-v0.1-preview.pt
