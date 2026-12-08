# Mythologic/mark

## Resumen

Mark-38M es un modelo de clasificación de tokens (token-classification) de 38,7 millones de parámetros desarrollado por Mythologic. Su tarea es la restauración de diacríticos, tonos y marcas de vocalización en texto escrito sin ellos, cubriendo 37 idiomas que incluyen lenguas tonales (yoruba, akan, ewe, igbo, lingala), abjads (árabe, hebreo moderno) y ortografías latinas con diacríticos (español, francés, portugués, turco, checo, polaco, vietnamita, rumano).

La innovación principal es que opera directamente sobre los 256 valores de byte UTF-8, sin tokenizador de subpalabras ni diccionarios. Cada byte de entrada recibe una etiqueta de operación de un vocabulario discreto de 1.073 etiquetas (KEEP, sustitución P:src->dst o adjunción de marcas combinantes M:hex), lo que garantiza estructuralmente que cada carácter de salida mapea 1 a 1 con el flujo de entrada. Esto elimina la posibilidad de alucinar, insertar, borrar o reordenar palabras base.

El modelo se distribuye en formatos nativos para dispositivos: un grafo ONNX INT8 de 41,77 MB para CPU y WebAssembly, y un paquete Core ML compilado para el Apple Neural Engine. Con 44 descargas y 6 likes en Hugging Face, es una herramienta de nicho orientada a inferencia en el borde (edge AI) más que a generación de texto general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conv-Transformer a nivel de byte (byte-level) |
| Parametros totales | 38,7 M (38.7M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 (ONNX); Core ML compilado; pesos PyTorch de precision completa |
| Idiomas soportados | 37: ak, ar, az, ca, cs, cy, ee, es, ff, fr, ga, gn, ha, he, hr, ht, hu, ig, ku, ln, lt, lv, mi, pl, pt, qu, ro, sk, sl, sm, sr, tk, tr, uz, vi, wo, yo |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (INT8), Core ML, PyTorch (safetensors presumiblemente; no confirmado en la informacion) |

## Arquitectura y entrenamiento

Mark-38M es un Conv-Transformer que procesa bytes UTF-8 en lugar de subpalabras. El autor justifica esta eleccion: los tokenizadores BPE y WordPiece se degradan con texto diacritizado porque la entrada sin marcar y la salida marcada comparten caracteres base pero difieren en secuencias de bytes; las formas de normalizacion Unicode (NFC precompuesta frente a NFD descompuesta) fragmentan los diacriticos combinantes en tokens huerfanos y multiplican la longitud de secuencia de forma impredecible; y los vocabularios de subpalabras no generalizan a pilas de tonos combinantes raras (por ejemplo, M:0300+0301).

El modelo emite una etiqueta por byte de un vocabulario de 1.073 operaciones: KEEP para mantener el byte subyacente, P:src->dst para sustituir un caracter y M:hex para adjuntar marcas Unicode combinantes con normalizacion canonica (NFC). La garantia invariante es que cada caracter de salida mapea 1 a 1 con el flujo de entrada, por lo que el modelo es estructuralmente incapaz de inventar, insertar, eliminar o reordenar palabras base.

No se detalla en la informacion proporcionada el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se empleo RLHF o DPO. El tag arxiv:2004.14811 corresponde al corpus de referencia Yoruba YAD (Asahiah et al., Orife) usado para evaluacion, no necesariamente al entrenamiento.

## Capacidades

- Restauracion de diacriticos, tonos y marcas de vocalizacion en 37 idiomas, incluyendo lenguas tonales (yoruba, akan, ewe, igbo, lingala), abjads (arabe, hebreo moderno) y ortografias latinas con diacriticos.
- Desambiguacion morfologica, analisis de cadenas de cliticos y resolucion de concordancia sintactica bajo restricciones estrictas de preservacion.
- Garantia invariante de preservacion: cada caracter de salida mapea 1 a 1 con la entrada; no puede alucinar, insertar, borrar ni reordenar palabras base.
- Operacion sin tokenizador de subpalabras ni busquedas en diccionario.
- Soporte de normalizacion Unicode canonica (NFC) mediante descomposicion/composicion.
- Inferencia en dispositivo: ONNX INT8 para CPU y WebAssembly, Core ML para Apple Neural Engine.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, vision ni audio en la informacion disponible.

## Casos de uso

- Normalizacion de texto yoruba en corpus digitales: el modelo restaura tonos y diacriticos en texto plano (por ejemplo, de redes sociales o mensajes SMS) con un DER del 15,88% frente al 69,10% de la entrada sin marcar, util para pipelines de NLP y busqueda en lenguas tonales.
- Vocalizacion de texto arabe y hebreo moderno: anade harakat y marcas de vocalizacion para sintesis de voz, ensenanza de lenguas o desambiguacion de homografos en busqueda, con precision de posicion marcada del 94,86% en arabe.
- Correccion ortografica en espanol, frances, portugues y catalan: restaura tildes y cedillas (comio frente a comio con tilde, c frente a c con cedilla) en textos escritos sin diacriticos, con precisiones del 98,22%, 99,47%, 98,09% y 94,85% respectivamente.
- Preprocesamiento para TTS y ASR en lenguas de bajos recursos: como paso previo a la sintesis de voz, restaura marcas tonales que cambian el significado lexico, mejorando la naturalidad y la inteligibilidad en idiomas como akan, ewe o igbo.
- Inferencia en el borde y navegador: el grafo ONNX INT8 de 41,77 MB permite ejecutar la restauracion en CPU o WebAssembly dentro del navegador sin backend, adecuado para correctores ortograficos en linea y aplicaciones web sin servidor.
- Aplicaciones moviles en iOS: el paquete Core ML compilado aprovecha el Apple Neural Engine para restaurar diacriticos en tiempo real en teclados, apps de mensajeria o lectores, con una latencia de 50,07 ms por frase y unas 20 frases por segundo en Apple Silicon.
- Enriquecimiento de corpus para investigacion linguistica: la garantia de preservacion 1 a 1 permite anadir marcas a corpus sin riesgo de corrupcion textual (0,0139% de corrupcion, cero palabras inventadas o eliminadas en el test YAD).

## Benchmarks y rendimiento

Resultados en el conjunto de test oficial Yoruba YAD (3.330 frases, 142k caracteres):

| Sistema | DER | WER | CER | Alucinacion / invencion | Latencia |
|---|---|---|---|---|---|
| Mark-38M | 15,88% | 19,38% | 5,58% | 0,0139% | 50,07 ms/frase |
| Entrada sin marcar (baseline identidad) | 69,10% | 78,40% | 21,20% | 0,0000% | — |
| Mejora absoluta | -53,22% | -59,02% | -15,62% | Cero deriva de texto | 20 frases/s (Apple Silicon) |

Evaluacion conjunta de 37 idiomas: 93,69% de precision macro en posiciones marcadas y puntuacion compuesta de 0,8419. Trece idiomas alcanzan 100% de Exact Match y 0,00% de CER en las pruebas de benchmark. Precisones por idioma destacadas: azerbaiyano 99,65%, frances 99,47%, turco 99,02%, espanol 98,22%, portugues 98,09%, irlandes 98,07%, serbio 98,07%, polaco 97,89%, akan 97,88%, croata 97,84%, turkmeno 97,80%, lituano 97,79%, rumano 97,41%, ewe 97,39%, esloveno 97,39%, eslovaco 97,21%, leton 96,86%, kurdo 96,51%, igbo 96,30%, hungaro 95,60%, checo 95,47%, criollo haitiano 95,47%, arabe 94,86%, catalan 94,85%, wolof 93,07%, hausa 92,18%, samoano 90,98%, vietnamita 90,98%, guarani 88,61%.

Paridad de cuantizacion: INT8 coincide con PyTorch de precision completa con un 99,64% de paridad de caracteres (822 de 825 caracteres en 74 pruebas de evaluacion).

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; el grafo ONNX INT8 ocupa 41,77 MB y los pesos de precision completa rondan los 155 MB (38,7M parametros en FP32), por lo que cabe en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: no se especifican; el modelo esta disenado para CPU, WebAssembly y Apple Neural Engine. Cualquier GPU consumer (RTX 3060 en adelante) puede ejecutarlo con holgura.
- Cabe en GPU consumer: si, en cualquier GPU consumer y en la mayoria de CPUs modernas.
- Opciones de despliegue: ONNX Runtime (CPU y WebAssembly), Core ML (Apple Neural Engine), PyTorch. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: 50,07 ms por frase y aproximadamente 20 frases por segundo en Apple Silicon.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de comparativas con otros modelos de restauracion de diacriticos. El unico sistema de referencia incluido es la linea base de entrada sin marcar (DER 69,10%, WER 78,40%, CER 21,20%), frente a la cual Mark-38M mejora en 53,22, 59,02 y 15,62 puntos porcentuales respectivamente. Para alternativas especificas de la misma categoria: no disponible.

## Limitaciones y advertencias

- El modelo no genera texto libre: es un etiquetador de tokens que solo restaura marcas sobre el texto de entrada. No sirve para generacion, razonamiento, codigo ni matematicas.
- Riesgo de error en la restauracion: aunque la garantia invariante impide inventar o borrar palabras, puede asignar marcas incorrectas. El DER en yoruba es del 15,88%, y en idiomas como guarani (88,61%), vietnamita y samoano (90,98%) o hausa (92,18%) la precision es notablemente inferior.
- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible; el rendimiento varia fuertemente por idioma y por la calidad de la entrada sin marcar.
- Limitaciones de contexto o idioma: la longitud de contexto no se especifica; el modelo cubre 37 idiomas y no se garantiza su comportamiento fuera de ellos.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion y aviso de licencia; no se detallan restricciones adicionales.
- Caveat para produccion: la paridad INT8 es del 99,64% de caracteres, no del 100%, por lo que en produccion conviene validar el comportamiento cuantizado sobre el dominio concreto. La evaluacion se basa en conjuntos academicos y pruebas de benchmark; el rendimiento en texto real de dominio abierto puede diferir.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Mythologic/mark
- Corpus academico Yoruba YAD (Asahiah et al., Orife): https://arxiv.org/abs/2004.14811
