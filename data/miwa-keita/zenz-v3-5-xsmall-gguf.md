# Miwa-Keita/zenz-v3.5-xsmall-gguf

## Resumen

zenz-v3.5-xsmall-gguf es la version cuantizada en formato GGUF del modelo zenz-v3.5-xsmall, un modelo especializado en conversion kana-kanji (かな漢字変換) para japones, desarrollado por Miwa-Keita. No se trata de un modelo de proposito general, sino de un componente de conversion de lectura a escritura para teclados e IME japoneses, una tarea acotada donde los modelos pequenos bien entrenados superan a los grandes generalistas.

El modelo emplea una arquitectura decoder-only compacta con anchura 256, 8 capas, cuatro flujos residuales (HC4), un modulo Engram y atencion Grouped Query Attention con 8 cabezas de consulta y 2 de clave-valor. Las capas 4, 6 y 8 sustituyen la FFN densa por un MoE de 8 expertos con enrutado Top-1, de modo que cada token activa un solo experto. La longitud maxima de secuencia es de 256 tokens, coherente con el uso previsto: convertir una frase corta o un parrafo breve.

La relevancia de esta publicacion radica en su eficiencia: con unos 31 millones de parametros y cuantizacion Q8_0, el modelo realiza inferencias en decimas de milisegundo por token en CPU de dos hilos, lo que lo hace apto para ejecucion local en dispositivos de usuario final dentro de un IME. Esta version GGUF requiere un fork especifico de llama.cpp mantenido por azooKey.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con HC4, Engram y MoE Top-1 en capas 4, 6 y 8 |
| Parametros totales | 31.195.520 segun model card; 39.584.128 segun safetensors del repo base |
| Parametros activos | 1 experto de 8 por token en las capas MoE (total activo no disponible) |
| Longitud de contexto | 256 tokens (longitud maxima de secuencia) |
| Tipos de cuantizacion | Q8_0 (unico archivo publicado: ggml-model-Q8_0.gguf) |
| Idiomas soportados | Japones (ja) |
| Licencia | no disponible |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo es un decoder-only de 8 capas con dimension oculta de 256. Incorpora cuatro flujos residuales (HC4), un modulo Engram, y Grouped Query Attention con 8 cabezas de consulta compartiendo 2 cabezas de clave-valor, lo que reduce el coste de memoria del KV cache. Las capas 4, 6 y 8 usan una FFN con mezcla de expertos de 8 unidades y enrutado Top-1, activando un unico experto por token. La longitud maxima de secuencia es de 256 tokens.

No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. El modelo esta especializado exclusivamente en la tarea de conversion kana-kanji, por lo que su entrenamiento se orienta a pares de lectura-escritura en japones en lugar a corpus generales. La model card no detalla innovaciones adicionales como decodificacion especulativa.

## Capacidades

- Conversion kana-kanji: transforma texto en kana (lectura fonetica) a la representacion correcta en kanji, kana y simbolos.
- Desambiguacion contextual: selecciona la grafia correcta segun el contexto de la frase, con soporte tanto de contexto previo como sin el.
- Ejecucion local en CPU: disenado para integrarse en IME y teclados japoneses con latencia de decimas de milisegundo.
- Generacion de una unica hipotesis de conversion por invocacion (tarea de seq2seq acotada).
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- Capacidades multilingues limitadas al japones.

## Casos de uso

- IME japones de escritorio: integrado como motor de conversion en un teclado o IME, convierte la lectura en kana a texto con kanji mientras el usuario escribe, con latencia inferior a 2 ms por 16 tokens en CPU de dos hilos.
- Teclado movil japones: el modelo cabe en dispositivos de gama baja gracias a su tamano (31 M de parametros) y a la cuantizacion Q8_0, permitiendo conversion en el propio dispositivo sin conexion.
- Correccion de transcripciones: convierte salidas foneticas de reconocimiento de voz en japones a texto escrito con la grafia correcta.
- Normalizacion de texto en pipelines de NLP: etapa previa que resuelve lecturas ambiguas antes de tareas de analisis morfologico o traduccion.
- Generacion de subtitulos asistida: conversion de lecturas a kanji en flujos de post-edicion de subtitulos japoneses.
- Herramientas de accesibilidad: asistencia a usuarios que escriben en kana y necesitan la conversion automatica a kanji en tiempo real.
- Evaluacion comparativa de IME: referencia reproducible para medir precision de conversion con AJIMEE-Bench sobre JWTD v2/v1.

## Benchmarks y rendimiento

Resultados en AJIMEE-Bench (JWTD v2/v1, 200 preguntas, Q8_0 GGUF, decodificacion greedy, mismo decoder CPU). Precision medida como coincidencia exacta de la primera hipotesis con la respuesta correcta:

| Modelo | acc@1 | Con contexto | Sin contexto |
|---|---:|---:|---:|
| zenz-v3.5-xsmall | 75,0 % (150/200) | 72/100 | 78/100 |
| zenz-v3.2-xsmall | 71,0 % (142/200) | 66/100 | 76/100 |

Velocidad de inferencia (Apple M2 Pro, Q8_0 GGUF, KV cache de 64 tokens, p50 en ms, 64 repeticiones x 4 rondas):

| Modelo | Backend | 1 token | 8 tokens | 16 tokens |
|---|---|---:|---:|---:|
| zenz-v3.5-xsmall | CPU 2 hilos | 0,295 | 1,041 | 1,900 |
| zenz-v3.5-xsmall | Metal | 1,006 | 1,239 | 1,636 |
| zenz-v3.2-xsmall | CPU 2 hilos | 0,660 | 2,366 | 4,438 |
| zenz-v3.2-xsmall | Metal | 0,906 | 1,256 | 1,802 |

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo Q8_0 ocupa aproximadamente 0,1 GB, por lo que cabe holgadamente en cualquier GPU consumer y en memoria de dispositivo movil.
- GPU recomendadas: no requiere GPU; funciona en CPU. En Apple Silicon se puede usar el backend Metal.
- Cabe en GPU consumer: si, en cualquier GPU con mas de 1 GB de memoria, aunque el uso previsto es CPU.
- Opciones de despliegue: llama.cpp mediante el fork de azooKey (https://github.com/azooKey/llama.cpp/pull/1/). No se ha confirmado compatibilidad con vLLM, Ollama o TGI.
- Latencia: 0,295 ms por token en CPU de 2 hilos (M2 Pro); 1,9 ms para 16 tokens. Throughput no publicado en tokens por segundo, pero implicito en las cifras anteriores.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | acc@1 (AJIMEE-Bench) | Licencia | Formato |
|---|---|---:|---:|---|---|
| zenz-v3.5-xsmall | 31,2 M | 256 | 75,0 % | no disponible | GGUF, safetensors (base) |
| zenz-v3.2-xsmall | no disponible | no disponible | 71,0 % | no disponible | GGUF |
| Otros motores de conversion kana-kanji (p. ej. MeCab, Sudachi) | no disponible | no aplica | no disponible | no disponible | no disponible |

La comparativa directa con el predecesor zenz-v3.2-xsmall muestra una mejora de 4 puntos porcentuales en acc@1 y una reduccion de latencia de mas del 50 % en CPU. No se dispone de datos de benchmarks frente a motores de conversion basados en reglas o diccionarios.

## Limitaciones y advertencias

- Modelo altamente especializado: no es util para generacion de texto general, codigo, matematicas ni conversacion.
- Longitud de contexto de solo 256 tokens, insuficiente para documentos largos.
- Unicamente soporta japones; no hay capacidades multilingues.
- Licencia no especificada en la informacion disponible, por lo que no se puede confirmar el uso comercial sin consultar al autor.
- Requiere un fork especifico de llama.cpp (azooKey); puede no funcionar con versiones estandar del runtime.
- Riesgo de alucinacion en lecturas ambiguas o nombres propios poco frecuentes, inherente a la tarea de conversion.
- No se han publicado detalles sobre sesgos del dataset de entrenamiento.
- La discrepancia entre el recuento de parametros de la model card (31,2 M) y los safetensors del repo base (39,6 M) debe tenerse en cuenta al planificar el despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Miwa-Keita/zenz-v3.5-xsmall-gguf
- Modelo base: https://huggingface.co/Miwa-Keita/zenz-v3.5-xsmall
- Fork de llama.cpp requerido: https://github.com/azooKey/llama.cpp/pull/1/
- AJIMEE-Bench: https://github.com/ensan-hcl/AJIMEE-Bench
