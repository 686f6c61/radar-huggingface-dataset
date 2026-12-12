# amkyawdev/zero-lite-v1

## Resumen

zero-lite-v1 es un kit de ajuste fino (fine-tuning) publicado por amkyawdev para adaptar el modelo de sintesis de voz Nara Mini v1 (arquitectura Kokoro/StyleTTS2, 82M de parametros) al birmano (myanmar) con seis voces diferenciadas. El repositorio no contiene pesos entrenados: es un paquete de scripts, listas de datos preprocesadas, tablas de simbolos y configuraciones que permiten reproducir el entrenamiento sobre el dataset zero-vc-lite.

El modelo resuelve el problema de generar habla en birmano con identidades de voz controladas (tres masculinas y tres femeninas) a partir de un modelo base ya entrenado para ese idioma. La relevancia actual es que el birmano es un idioma de bajos recursos en TTS y este kit reduce la barrera de entrada: incluye el frontend de grafema-a-fonema (G2P) birmano, la conversion de pesos de Nara a formato StyleTTS2 y un cuaderno de Colab que ejecuta el flujo completo en una GPU T4 gratuita.

El modelo base Nara Mini v1 es un TTS de 82M de parametros con licencia Apache-2.0. El kit esta pensado para producir un checkpoint por voz (no un modelo multispeaker unico), con un coste estimado de 1 a 3 GPU-horas por voz en una A100 o RTX 4090 para 6 epocas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | StyleTTS2 / Kokoro (Nara Mini v1), 82M de parametros |
| Parametros totales | 82M (modelo base Nara Mini v1) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no de contexto textual) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | birmano (my) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (Nara base); exportacion a ONNX (encoder/decoder) para voice packs; checkpoint StyleTTS2 en `.pth` durante el entrenamiento |

## Arquitectura y entrenamiento

El modelo base Nara Mini v1 emplea la arquitectura StyleTTS2 en la variante Kokoro, un sistema TTS no autorregresivo que separa la prediccion de duraciones y prosodia de la generacion acustica. La interfaz ONNX documentada expone un encoder que recibe tokens (int64[1,T]) y un vector de estilo (float[1,256]) y devuelve duraciones, prosodia (1,640,T) y representacion textual (1,512,T); el decoder recibe prosodia, texto y estilo y produce audio. El vocabulario consta de 178 simbolos y el modelo usa 7 vectores de estilo agrupados por longitud de token (centros de 82 a 202).

El kit de fine-tuning incluye el frontend G2P birmano de Nara (vendorizado, Apache-2.0), un script de fonemizacion del dataset, la generacion de la tabla de simbolos de 178 entradas a partir de `voice.json`, la conversion de pesos safetensors de Nara a checkpoint StyleTTS2 y una configuracion de entrenamiento en dos etapas (`train_first.py` y `train_second.py`). El dataset zero-vc-lite contiene 2.773 clips (3,25 h) a 24 kHz de 6 hablantes; tras el filtro de 1 s / 12 fonemas quedan 2.501 clips de entrenamiento. No se documenta el uso de RLHF ni DPO; el proceso es ajuste supervisado sobre el modelo preentrenado.

## Capacidades

- Sintesis de voz (text-to-speech) en birmano a partir de texto escrito.
- Generacion de seis identidades de voz diferenciadas (min_khant, thiha, yadanar, nway_nway, zayar, thinzar), cada una como red ajustada independiente.
- Frontend G2P birmano incluido, con cobertura de fonemas del 100% en una muestra de 200 clips (solo faltan simbolos exclusivos del ingles: C, D, N, P, que se descartan en entrenamiento).
- Exportacion a voice packs ONNX con el esquema fijo encoder/decoder de Nara.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo puramente acustico.
- No dispone de modo thinking, vision ni audio de entrada.

## Casos de uso

- Generacion de audiolibros y contenido editorial en birmano: el modelo permite sintetizar texto largo con una voz consistente por personaje o seccion, eligiendo entre las seis personas entrenadas.
- Locucion para videos y podcasts: al disponer de tres voces masculinas y tres femeninas, se puede asignar una identidad estable a cada narrador en producciones seriadas.
- Sistemas de accesibilidad para lectores de pantalla en birmano: un TTS ligero de 82M de parametros puede ejecutarse en local y convertir texto de interfaz en habla con baja latencia.
- Asistentes de voz para dispositivos embebidos: la exportacion a ONNX con encoder/decoder separados permite desplegar en hardware modesto sin dependencia de la nube.
- Prototipado de interfaces conversacionales en birmano: el kit de Colab permite entrenar una voz nueva en una T4 gratuita y validar la calidad antes de invertir en datos adicionales.
- Investigacion en TTS de bajos recursos: sirve como receta reproducible para adaptar un modelo Kokoro/StyleTTS2 a un idioma con pocos datos, con listas de entrenamiento y validacion ya preparadas.
- Doblaje y localizacion de contenido: la calibracion de tono por persona del dataset facilita mantener un registro de voz coherente en distintos fragmentos de un mismo proyecto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas objetivas (MOS, similitud de hablante, WER) ni comparaciones cuantitativas con otros sistemas TTS en birmano.

## Requisitos de hardware

- Entrenamiento: GPU CUDA con al menos 10 GB de VRAM; el flujo documentado se ha disenado para una T4 gratuita de Colab.
- Coste estimado de entrenamiento: 1 a 3 GPU-horas por voz en A100 o RTX 4090 para 6 epocas, con 0,3 a 0,8 h de audio por voz.
- GPU recomendadas para entrenamiento: A100, RTX 4090; valido tambien en T4 (Colab).
- Inferencia: no se documentan requisitos de VRAM para el modelo de 82M; por tamano, es apto para GPU de consumo e incluso CPU, aunque no se aportan cifras concretas.
- Opciones de despliegue: exportacion a ONNX (encoder/decoder) para runtime de Nara; entrenamiento mediante el framework kokoro-deutsch con `accelerate`; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo TTS).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Idioma | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| zero-lite-v1 (kit) | 82M (base Nara Mini v1) | birmano | no aplica | Apache-2.0 | Pesos no publicados (solo kit) |
| Nara Mini v1 | 82M | birmano | no aplica | Apache-2.0 | Pesos publicados en Hugging Face |
| Kokoro (original) | no disponible en la informacion | multilingue (segun variante) | no aplica | Apache-2.0 | Pesos publicados |
| StyleTTS2 | no disponible en la informacion | ingles principalmente | no aplica | MIT (segun repositorio original) | Pesos y codigo publicados |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- El repositorio no contiene pesos entrenados: es un kit listo para ejecutar, no un modelo desplegable de inmediato.
- Nara es un modelo por voz: seis personas implican seis redes ajustadas independientes, no un modelo multispeaker unico; el despliegue requiere cargar un checkpoint por voz.
- Con 0,3 a 0,8 h de audio por voz se puede esperar similitud de voz, no calidad de estudio; mas datos por hablante es la mejora principal segun el autor.
- Riesgo de alucinacion acustica y prosodia inestable si se entrena con pocas epocas; el autor recomienda aumentar epocas en ese caso.
- Cobertura de fonemas limitada: los simbolos exclusivos del ingles (C, D, N, P) se descartan, lo que puede afectar a prestamos linguisticos.
- La licencia del modelo es Apache-2.0, pero el dataset es CC BY-SA 4.0 y dos hablantes provienen de un corpus sin licencia declarada, lo que puede condicionar el uso comercial de los checkpoints resultantes.
- No se documentan sesgos de genero, edad o dialecto en las seis voces; la calibracion de tono del dataset puede introducir sesgos de registro no evaluados.
- No apto para tareas de razonamiento, codigo, matematicas ni agentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/amkyawdev/zero-lite-v1
- Dataset zero-vc-lite: https://huggingface.co/datasets/amkyawdev/zero-vc-lite
- Modelo base Nara Mini v1: https://huggingface.co/YeeNyunn/nara-mini-v1
- Framework de entrenamiento (kokoro-deutsch): https://github.com/semidark/kokoro-deutsch
