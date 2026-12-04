# kalebzmm/lume-chatterbox-ptbr-onnx

## Resumen

Lume-chatterbox-ptbr-onnx es un paquete de síntesis de voz (TTS) derivado de Chatterbox de Resemble AI, adaptado al portugues de Brasil y exportado a ONNX para ejecucion completamente en dispositivo (on-device). Lo publica el usuario kalebzmm como componente del lector de libros Lume, dentro de su funcion de "narracion escenificada". El modelo combina un modelo de lenguaje T3 basado en Llama de 0,5 mil millones de parametros con un decodificador de flow matching S3Gen y un vocoder HiFT, produciendo audio a 24 kHz.

La relevancia de este paquete radica en su enfoque de despliegue: el modelo de lenguaje esta cuantizado a 4 bits (MatMulNBits) y todo el grafo se ejecuta con ONNX Runtime en el telefono, sin necesidad de servidores ni conexion. Incluye dos voces brasilenas precalculadas (condicionamiento de hablante empaquetado) y una proyeccion de exageracion emocional, lo que permite narrar con cierta expresividad sin coste de computo adicional en tiempo de inferencia.

El repositorio ocupa unos 0,6 GB y se distribuye bajo licencia MIT. No es un modelo entrenado desde cero, sino un port y una adaptacion de pesos existentes: los pesos en portugues de Brasil provienen del fine-tune multilingue oficial de Resemble AI, y la estructura del grafo ONNX se basa en el trabajo de hugbos. La ficha, por tanto, debe leerse como la de un artefacto de despliegue mas que como la de un modelo con entrenamiento propio documentado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TTS en dos etapas: modelo de lenguaje T3 (Llama 0,5B) + decodificador flow matching S3Gen (4 pasos) + vocoder HiFT |
| Parametros totales | 0,5 mil millones en el modelo de lenguaje T3; el resto de componentes (decoder, vocoder) no se detalla |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4 bits (MatMulNBits) para el modelo de lenguaje; float16 para tablas de embeddings; float32 para la proyeccion emocional |
| Idiomas soportados | Portugues de Brasil (pt) |
| Licencia | MIT |
| Formato de pesos | ONNX (grafos con datos externos), tablas de embeddings en float16 little-endian, tokenizer en JSON |

## Arquitectura y entrenamiento

El paquete sigue la arquitectura de Chatterbox: un modelo de lenguaje autorregresivo T3 que genera tokens de habla a partir de tokens de texto, seguido de un decodificador S3Gen basado en flow matching que convierte esos tokens en mel-espectrogramas en cuatro pasos, y un vocoder HiFT que sintetiza la forma de onda final a 24 kHz. El modelo T3 se apoya en una base Llama de 0,5B con cache KV y guiado libre de clasificador (CFG) configurado en el grafo. La exportacion a ONNX separa el modelo de lenguaje, el decodificador, el vocoder y las tablas de embeddings en ficheros independientes, con los datos de los pesos cuantizados almacenados aparte.

No se documenta en la informacion disponible ningun entrenamiento adicional por parte del autor: los pesos en portugues provienen del fine-tune oficial Chatterbox-Multilingual-pt-br de Resemble AI, y la estructura del grafo ONNX se toma del port de hugbos. La unica transformacion propia es la cuantizacion a 4 bits del modelo de lenguaje y el empaquetado del condicionamiento de hablante para dos voces brasilenas, calculado a partir de extractos de dominio publico de la grabacion de *Dom Casmurro* en LibriVox. No hay datos sobre numero de tokens de entrenamiento, composicion del dataset ni etapas de RLHF o DPO.

## Capacidades

- Sintesis de voz en portugues de Brasil a partir de texto, con salida a 24 kHz.
- Dos voces precalculadas incluidas en el paquete (condicionamiento de hablante completo: cond, tok, feat y xvec).
- Control de exageracion emocional mediante una proyeccion dedicada (`emotion_w.f32`), que permite modular la expresividad de la narracion.
- Tokenizador multilingue de grafemas de Chatterbox incluido, aunque el modelo esta orientado al portugues.
- Ejecucion completamente local con ONNX Runtime, sin dependencia de red ni de GPU de servidor.
- Pensado para narracion de libros por fragmentos, con generacion por turnos.
- No se documenta soporte de tool calling, agentes, vision ni audio de entrada.

## Casos de uso

- Narracion de libros electronicos en android: integrado en el lector Lume, el modelo sintetiza cada parrafo en el propio telefono, lo que permite leer sin conexion y sin enviar el texto del usuario a un servidor.
- Audiolibros en portugues de Brasil: la combinacion de dos voces y control de emocion permite alternar narrador y dialogos con distintos grados de expresividad dentro de un mismo capitulo.
- Aplicaciones de accesibilidad: lectura en voz alta de contenido para usuarios con discapacidad visual, con latencia local y sin coste por peticion.
- Aprendizaje de idiomas: reproduccion de frases en portugues brasileno con entonacion variable para practicar comprension auditiva.
- Asistentes de voz embebidos: generacion de respuestas habladas en dispositivos de bajos recursos, aprovechando la cuantizacion a 4 bits y el tamano reducido del paquete (0,6 GB).
- Prototipado de interfaces conversacionales: su naturaleza ONNX facilita la integracion en apps moviles y de escritorio sin infraestructura de inferencia dedicada.
- Contenido de video corto: generacion de locuciones en portugues para piezas de duracion breve, dado el caracter por turnos de la generacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El paquete esta disenado para ejecucion on-device con ONNX Runtime; el autor lo orienta a telefonos android.
- VRAM estimada: no disponible de forma explicita. El modelo de lenguaje esta cuantizado a 4 bits y el repositorio completo ocupa unos 0,6 GB, por lo que la huella de memoria es moderada para un dispositivo movil.
- GPU recomendadas: no se especifican. Al ser un despliegue ONNX para movil, se espera ejecucion en CPU o en aceleradores integrados (NPU/GPU del telefono) mediante los execution providers de ONNX Runtime.
- Cabe en GPU de consumo: previsiblemente si, dado el tamano de 0,5B del modelo de lenguaje y la cuantizacion a 4 bits, aunque no hay cifras publicadas.
- Opciones de despliegue: ONNX Runtime (unica via documentada); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Lume-chatterbox-ptbr-onnx | 0,5B (T3) | No disponible | pt | MIT | ONNX |
| ResembleAI/chatterbox | No disponible | No disponible | Multilingue | MIT | PyTorch |
| ResembleAI/Chatterbox-Multilingual-pt-br | No disponible | No disponible | pt | MIT | PyTorch |
| hugbos/chatterbox-multilingual-ONNX-v2 | No disponible | No disponible | Multilingue | No disponible | ONNX |

La comparativa se limita a los modelos de la misma familia, ya que no se dispone de datos de rendimiento de alternativas TTS de otros desarrolladores en la informacion proporcionada. Frente a los originales en PyTorch, la version Lume anade la cuantizacion a 4 bits y el empaquetado de voces, a costa de perder el watermark Perth que la libreria oficial inserta en la salida.

## Limitaciones y advertencias

- Solo soporta portugues de Brasil; no se garantiza calidad en otras variantes del portugues ni en otros idiomas.
- El paquete no anade el watermark Perth de Resemble AI que la libreria oficial incluye; el autor advierte de que debe usarse de forma responsable, lo que complica la trazabilidad de audio sintetico.
- Las voces de referencia se calcularon a partir de grabaciones de LibriVox de dominio publico; el uso comercial de la voz derivada debe verificarse segun la normativa aplicable.
- Al ser un port ONNX y no un modelo entrenado por el autor, no hay garantias documentadas sobre calidad, sesgos o robustez mas alla de las del modelo original de Resemble AI.
- No se dispone de informacion sobre limites de longitud de texto por generacion ni sobre el comportamiento en secuencias largas.
- Riesgo de alucinacion acustica: como todo TTS autorregresivo, puede producir artefactos o prosodia incorrecta en entradas atipicas.
- El modelo tiene 21 descargas y 0 likes en el momento de la consulta, por lo que la validacion por parte de la comunidad es practicamente inexistente.
- La licencia MIT permite uso comercial, pero conviene revisar las condiciones del modelo base y del fine-tune de origen.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kalebzmm/lume-chatterbox-ptbr-onnx
- Modelo base Chatterbox: https://huggingface.co/ResembleAI/chatterbox
- Fine-tune en portugues de Brasil: https://huggingface.co/ResembleAI/Chatterbox-Multilingual-pt-br
- Estructura del grafo ONNX de referencia: https://huggingface.co/hugbos/chatterbox-multilingual-ONNX-v2
