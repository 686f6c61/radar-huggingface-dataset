# Klewik/indic-tts-bench

## Resumen

`indic-tts-bench` no es un modelo de aprendizaje automatico, sino un banco de pruebas de investigacion (M.Tech dissertation, NSUT New Delhi) para estudiar si la conversion grafema-a-fonema (G2P) explicita en Devanagari sigue siendo necesaria en sintesis de voz neuronal. La hipotesis central es si las arquitecturas modernas de TTS absorben por si solas la eliminacion de schwa del hindi a partir de los datos, y si la respuesta depende de la arquitectura y del volumen de datos disponible.

El diseno experimental usa el hindi como caso de prueba y el marati como control: comparten escritura, conversor y repertorio de fonemas, pero el marati no presenta eliminacion de schwa medial. Se construye una escala de datos (data ladder) que va de 10 horas a 10 minutos manteniendo fijos hablante, dominio y cadena de grabacion, de modo que la unica variable sea el nivel de recursos.

El repositorio se encuentra en fase temprana: fases 0 a 2 completas (corpus estandarizados, particiones congeladas y verificadas por checksum, y escala de datos construida), pero sin ningun entrenamiento realizado todavia. El front end G2P obtiene un 83,0% (39/47) de acierto frente a juicio de hablantes nativos. Es relevante como infraestructura metodologica reproducible para evaluar TTS en lenguas indoarias, no como artefacto listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (banco de pruebas; los wrappers de entrenamiento por arquitectura aun no existen) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | hindi (caso de prueba) y marati (control) |
| Licencia | no disponible |
| Formato de pesos | no disponible (no hay pesos entrenados; resultados en `results/raw/` como filas por enunciado) |

## Arquitectura y entrenamiento

No se ha definido una arquitectura de modelo concreta: el repositorio planea un wrapper fino por arquitectura en `src/train/` con un esquema de configuracion compartido, pero esa carpeta es el siguiente paso a construir. El componente implementado es el front end G2P en `src/g2p/`, que convierte grafemas Devanagari a fonemas y que constituye la variable que el estudio mide.

El diseno de datos incluye descarga, limpieza, particiones congeladas y verificadas por checksum, y alineamiento forzado (`src/data/`). La escala de datos de 10 horas a 10 minutos permite aislar el efecto del nivel de recursos. Las reglas de reproducibilidad son estrictas: cada ejecucion lleva un fichero de configuracion YAML y un hash de commit de git, cada metrica se escribe por enunciado sin preagregar, y `RESULTS.md` solo se amplia, nunca se reescribe. No se reporta ninguna diferencia menor que la varianza entre semillas medida.

## Capacidades

- Conversion G2P de Devanagari a fonemas para hindi, con un 83,0% (39/47) de acierto frente a juicio de hablantes nativos.
- Analisis de errores documentado en `RESULTS.md` (entrada del 1 de octubre).
- Lista de palabras con schwa en disputa y pronunciaciones de referencia en `stresstests/`.
- Evaluacion de TTS con metricas MCD, F0, ASR-WER, MOS predicho y RTF (`src/eval/`).
- Gestion de trabajos headless en Kaggle (`src/kaggle/`) y scripts para pasos que requieren red (`scripts/`).
- Generacion de tablas, graficos y estadistica en `src/analysis/`.
- No incluye generacion de texto, razonamiento, codigo, vision, tool calling ni capacidades de agente.

## Casos de uso

- Evaluacion de arquitecturas TTS en hindi: comparar si modelos neuronales aprenden la eliminacion de schwa sin G2P explicito, usando el mismo corpus y particiones congeladas.
- Estudio de ablacion de recursos: reproducir la escala de 10 horas a 10 minutos para medir como degrada cada arquitectura al reducir datos, manteniendo hablante y dominio fijos.
- Control cross-linguistico hindi-marati: usar el marati como referencia sin schwa medial para aislar el efecto fonologico del efecto de datos.
- Benchmark de front ends G2P: la lista de `stresstests/` con pronunciaciones de referencia sirve para validar conversores alternativos en las mismas palabras conflictivas.
- Reproducibilidad de experimentos TTS: el esquema config YAML mas hash de commit permite regenerar cualquier cifra publicada, util para revision por pares.
- Evaluacion objetiva de TTS: el pipeline de metricas por enunciado (MCD, F0, ASR-WER, MOS predicho, RTF) se puede reutilizar en otros proyectos de sintesis de voz.
- Orquestacion en Kaggle: `src/kaggle/` permite lanzar trabajos de entrenamiento sin interfaz interactiva en entornos con GPU gratuita.

## Benchmarks y rendimiento

| Metrica | Resultado | Contexto |
|---|---|---|
| Acierto G2P frente a nativos | 83,0% (39/47) | Front end de Devanagari, evaluacion del 1 de octubre |

No se han publicado resultados de benchmarks de TTS (MCD, F0, ASR-WER, MOS) en la informacion disponible, ya que no se ha entrenado ningun modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (no hay modelos entrenados).
- GPU recomendadas: no disponible; el repositorio menciona ejecucion de trabajos headless en Kaggle.
- Cabe en GPU de consumo: no disponible.
- Opciones de despliegue: no disponible; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: la metrica RTF esta prevista en `src/eval/`, pero no hay valores publicados.

## Comparativa con modelos similares

No disponible. El repositorio no compara con otros modelos ni bancos de pruebas, y no se identifican alternativas equivalentes en la informacion proporcionada.

## Limitaciones y advertencias

- No contiene ningun modelo entrenado: la carpeta `src/train/` esta pendiente de construir.
- El front end G2P tiene un 16,9% de error (8 de 47 casos) frente a juicio nativo, lo que limita su uso como referencia.
- La licencia no esta declarada, por lo que no se puede asumir uso comercial.
- El repositorio ocupa 123,8 GB, lo que implica costes de almacenamiento y descarga considerables.
- El acceso a `huggingface.co` y `kaggle.com` esta restringido en el entorno de Claude descrito; los pasos que requieren red deben ejecutarse desde un terminal nativo.
- Las credenciales (`~/.kaggle/kaggle.json` y `~/.cache/huggingface/token`) deben mantenerse fuera del arbol compartido.
- El alcance linguistico se limita a hindi y marati; no hay soporte multilingue general.
- Al ser trabajo de tesis en curso, los resultados pueden cambiar y las particiones, aunque congeladas, corresponden a una fase temprana.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Klewik/indic-tts-bench
