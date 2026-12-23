# Blackboat/blitztext-cohere-nano-int8

## Resumen

Blitztext Cohere Nano int8 es una exportación a ONNX con cuantización int8 del modelo de reconocimiento automático del habla Cohere Transcribe 2.0 Nano, desarrollado originalmente por Cohere y Cohere Labs y modificado por Blackboat. El paquete contiene los ficheros de reconocimiento de voz que la aplicación Blitztext para Windows descarga y ejecuta en el PC cuando el usuario selecciona este modelo, con pesos int8 en las multiplicaciones de matrices del encoder y del decoder.

El modelo resuelve la transcripción de voz a texto en alemán e inglés sobre audio mono a 16 kHz, devolviendo texto con puntuación y mayúsculas. La exportación se organiza en tres grafos ONNX (frontend de audio, encoder y decoder con caché de clave/valor) y elimina la cabeza de timestamps por palabra respecto al modelo original. Con un tamaño de repositorio de 0,6 GB, está pensado para inferencia en CPU dentro de la aplicación de escritorio, no como librería reutilizable.

Su relevancia es limitada fuera de Blitztext: el autor indica explícitamente que no hay código listo para ejecutar los ficheros en otros entornos y que no se da soporte a ese uso. Para proyectos propios, la recomendación del autor es partir del modelo original CohereLabs/cohere-transcribe-2.0-nano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder de reconocimiento automático del habla (cohere-transcribe), exportado a tres grafos ONNX: frontend de audio, encoder y decoder con caché de clave/valor |
| Parametros totales | No disponible (el modelo base se denomina "nano"; los pesos ONNX ocupan aproximadamente 0,6 GB en int8) |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No disponible (audio mono a 16 kHz; `cohere.json` define límites para audio largo, sin cifra publicada) |
| Tipos de cuantizacion | int8 con cuantización por canal en las multiplicaciones de matrices del encoder y del decoder |
| Idiomas soportados | Alemán (de) e inglés (en) en esta exportación; el modelo original cubre 14 idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`.onnx` con ficheros `.data` asociados), más `cohere.json`, `tokenizer.json` y `LICENSE` |

## Arquitectura y entrenamiento

La arquitectura corresponde al modelo Cohere Transcribe 2.0 Nano, un sistema encoder-decoder para reconocimiento automático del habla. Blackboat lo ha exportado a ONNX en tres grafos independientes: un frontend de audio (`frontend.onnx`, 9.620 bytes más 1.184.256 bytes de datos), un encoder (`encoder.onnx`, 3.471.002 bytes más 496.539.648 bytes de datos) y un decoder con caché de clave/valor (`decoder.onnx`, 551.819 bytes más 142.659.584 bytes de datos). Las multiplicaciones de matrices del encoder y del decoder se han cuantizado a int8 con signo por canal. Se ha eliminado la cabeza de timestamps por palabra presente en el modelo original y se ha añadido `cohere.json` con los tokens de prompt para alemán e inglés y los límites de audio largo.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo original empleó RLHF o DPO. El autor no documenta innovaciones técnicas adicionales más allá de la exportación y la cuantización descritas. El modelo base procede de Cohere y Cohere Labs, en la revisión `5c711e69110b7a9759876fe2e1ad4d831ab7bdc8`.

## Capacidades

- Transcripción de voz a texto en alemán e inglés sobre audio mono a 16 kHz.
- Salida de texto con puntuación y mayúsculas.
- Procesamiento de audio largo mediante los límites definidos en `cohere.json`.
- Ejecución en CPU: la cuantización int8 está orientada a inferencia en procesador, sin requerir GPU.
- No incluye timestamps por palabra (cabeza eliminada en esta exportación).
- No hay soporte documentado de tool calling, agentes, razonamiento multi-paso ni capacidades multimodales distintas del audio.
- El modelo original cubre 14 idiomas, pero esta exportación solo configura alemán e inglés.

## Casos de uso

- Dictado en escritorio para Windows: la aplicación Blitztext descarga estos ficheros y los ejecuta en local para transcribir la voz del usuario en alemán, con inferencia en CPU gracias a los pesos int8 y a un paquete de 0,6 GB.
- Transcripción de notas de voz en alemán: el modelo procesa grabaciones mono a 16 kHz y devuelve texto puntuado y con mayúsculas, adecuado para convertir memorandos hablados en texto editable.
- Subtitulado sin marcas de tiempo: al haberse eliminado la cabeza de timestamps, el modelo sirve para generar transcripciones planas de audio en alemán o inglés, no para alinear subtítulos por palabra.
- Evaluación de precisión en alemán: el autor publica un WER de 7,35 % sobre el split de test completo de FLEURS en alemán, lo que permite usar el paquete como referencia reproducible en CPU con decodificación greedy.
- Integración solo dentro de Blitztext: los nombres de fichero, el layout, los ajustes de `cohere.json` y la etiqueta `v1` están diseñados para que la aplicación verifique tamaño y SHA-256 de cada fichero; cualquier otro uso queda fuera del soporte del autor.
- Punto de partida para cuantización propia: el autor remite al modelo original CohereLabs/cohere-transcribe-2.0-nano para quien quiera construir su propia integración, en lugar de reutilizar estos grafos ONNX.

## Benchmarks y rendimiento

| Metrica | Resultado | Condiciones |
|---|---|---|
| WER en alemán | 7,35 % (intervalo de confianza del 95 %: 6,79 a 7,92) | Windows Server 2025 x64, Intel Xeon 6973P-C, dos hilos, decodificación greedy en CPU |
| Conjunto de prueba | Split de test completo de FLEURS en alemán: 862 grabaciones, 18.664 palabras tras normalización, 3,15 horas de habla leída | WER contado sobre todas las palabras tras normalización de texto alemán, sobre la salida cruda del modelo |
| Intervalo de confianza | 10.000 muestras bootstrap de las grabaciones | No disponible para otros idiomas |

El autor advierte de que el resultado depende del procesador, ya que otras CPU ejecutan int8 de forma distinta y pueden alcanzar cifras diferentes. Además, el habla leída es más fácil que el dictado cotidiano, por lo que cabe esperar otros números con grabaciones propias. No se han publicado resultados de benchmarks para inglés ni comparativas con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el escenario previsto; el paquete está orientado a ejecución en CPU con pesos int8.
- Tamaño en disco: aproximadamente 0,6 GB para el conjunto de ficheros ONNX, `cohere.json` y `tokenizer.json`.
- GPU recomendadas: no disponible; no se documenta uso de GPU.
- Cabe en GPU de consumo: no disponible; el autor no publica requisitos de GPU.
- Opciones de despliegue: los ficheros están pensados exclusivamente para la aplicación Blitztext para Windows; el autor indica que no hay código listo para ejecutarlos en otros entornos y que no da soporte a ese uso. Para otras opciones de despliegue (vLLM, llama.cpp, Ollama, TGI) no hay información disponible.
- Latencia y throughput estimados: no disponible; la única medición publicada es el WER con dos hilos en un Intel Xeon 6973P-C.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Blitztext Cohere Nano int8 (este modelo) | No disponible (aprox. 0,6 GB en int8) | No disponible | WER 7,35 % en alemán (FLEURS, CPU, greedy) | Apache 2.0 | ONNX en Hugging Face, orientado a Blitztext para Windows |
| CohereLabs/cohere-transcribe-2.0-nano (modelo base) | No disponible | No disponible | No disponible en la información proporcionada | Apache 2.0 | Modelo original en Hugging Face, 14 idiomas |
| Otras alternativas de ASR | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes en la información proporcionada para comparar con modelos de terceros de la misma categoría.

## Limitaciones y advertencias

- Idiomas limitados en esta exportación: solo alemán e inglés, aunque el modelo original cubre 14 idiomas.
- Sin timestamps por palabra: la cabeza correspondiente se eliminó en la exportación, por lo que no se pueden obtener alineaciones temporales.
- Dependencia de la CPU: el WER medido varía según el procesador, porque la ejecución de int8 difiere entre arquitecturas.
- Dominio de evaluación restringido: el 7,35 % de WER corresponde a habla leída de FLEURS; el dictado cotidiano puede dar resultados peores.
- Sin código de ejecución reutilizable: los nombres de fichero, el layout, los ajustes de `cohere.json` y la etiqueta `v1` están atados a la aplicación Blitztext, que verifica tamaño y SHA-256 de cada fichero; el autor no da soporte a otros usos.
- Licencia Apache 2.0: permite uso comercial con atribución; el autor indica que Cohere no respalda esta exportación ni la aplicación.
- Riesgo de alucinación y sesgos: no se documentan en la información disponible; al ser un modelo de transcripción, los errores se manifiestan como sustituciones, omisiones o inserciones de palabras, no como texto inventado libre.
- Repositorio sin descargas ni valoraciones en el momento de la consulta (0 descargas, 0 likes), lo que limita la evidencia externa sobre su uso.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Blackboat/blitztext-cohere-nano-int8
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano/tree/5c711e69110b7a9759876fe2e1ad4d831ab7bdc8
- Dataset FLEURS: https://huggingface.co/datasets/google/fleurs
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
