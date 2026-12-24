# joo0112/DeepObfusCode

## Resumen
DeepObfusCode es un modelo de cifrado neuronal a nivel de caracter publicado por el usuario joo0112 en Hugging Face. Su objetivo es ofuscar tokens de codigo fuente transformandolos en cadenas ilegibles ("gibberish") y recuperarlos posteriormente mediante un segundo par de redes entrenado en direccion inversa.

Tecnicamente se compone de dos pares codificador-decodificador de tipo Transformer seq2seq implementados en Keras: uno directo (texto plano a cifrado) y otro inverso (cifrado a texto plano). El modelo opera caracter a caracter y usa atencion cruzada en cada paso de decodificacion. El repositorio tiene un tamano de 0.0 GB y no incluye datos sobre parametros, contexto, licencia ni idiomas.

Su relevancia actual es limitada: se trata de un artefacto experimental con 0 descargas y 0 likes, sin pipeline declarado ni informacion de rendimiento, orientado a investigacion sobre ofuscacion de codigo mediante modelos neuronales mas que a uso en produccion.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer seq2seq (dos pares codificador-decodificador: directo e inverso), a nivel de caracter |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (opera sobre vocabularios de caracteres definidos en vocab_meta.json) |
| Licencia | no disponible |
| Formato de pesos | Keras (.keras): encoder_fwd.keras, decoder_fwd.keras, encoder_rev.keras, decoder_rev.keras |

## Arquitectura y entrenamiento
DeepObfusCode sigue un esquema de cifrado neuronal simetrico. El par directo (encoder_fwd.keras y decoder_fwd.keras) transforma una entrada de texto plano en su representacion ofuscada: el codificador procesa los caracteres del token original y el decodificador genera el token cifrado caracter a caracter, atendiendo de forma cruzada a la salida del codificador en cada paso. El par inverso (encoder_rev.keras y decoder_rev.keras) se entrena en la direccion opuesta para recuperar el texto original a partir de la forma cifrada.

El entrenamiento se realizo sobre pares token/gibberish almacenados en token_pairs.json, con vocabularios de caracteres para texto plano y cifrado documentados en vocab_meta.json. No se dispone de informacion sobre numero de tokens de entrenamiento, composicion del dataset, uso de RLHF/DPO ni innovaciones tecnicas adicionales.

## Capacidades
- Cifrado y descifrado de tokens de codigo fuente caracter a caracter.
- Ofuscacion neuronal de texto plano a cadenas ilegibles (gibberish) mediante el par forward.
- Recuperacion del token original desde su forma ofuscada mediante el par reverse.
- Atencion cruzada del decodificador sobre la salida del codificador en cada paso.
- Implementacion en Keras con pesos separados por componente (cuatro ficheros .keras).
- No dispone de soporte documentado de tool calling, agentes, vision, audio ni modo de razonamiento.

## Casos de uso
- Investigacion academica sobre ofuscacion de codigo: permite experimentar con cifrado neuronal a nivel de caracter comparando la fidelidad de la reconstruccion forward/reverse.
- Pruebas de concepto de proteccion de identificadores: se podrian cifrar nombres de variables o tokens antes de exportar fragmentos de codigo, aun cuando la seguridad criptografica no esta garantizada.
- Estudio de robustez de modelos seq2seq: los dos pares permiten analizar la degradacion de la reconstruccion al aumentar la longitud del token.
- Generacion de datasets sinteticos de ofuscacion: serviria para producir pares token/cifrado y entrenar detectores o clasificadores de codigo ofuscado.
- Docencia sobre atencion cruzada y modelos encoder-decoder: la separacion en cuatro ficheros facilita inspeccionar cada componente en Keras.
- Prototipado en scripts de Keras: la API NeuralCipherEngine (encrypt_code / decrypt_code) permite integrar el modelo en flujos de investigacion sin infraestructura adicional.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM para inferencia: no disponible (el repositorio ocupa 0.0 GB y el numero de parametros no esta documentado).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: carga directa en Keras mediante el fichero encryption.py del repositorio del proyecto; no hay soporte documentado de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
No disponible: no se proporcionan modelos comparables en la informacion recibida.

## Limitaciones y advertencias
- Licencia no especificada: no se puede confirmar la legalidad del uso comercial.
- Sin datos de parametros, contexto ni rendimiento, lo que impide estimar coste de despliegue y calidad de cifrado.
- No es un esquema criptografico: el "cifrado" es una transformacion neuronal aprendida, sin garantias de seguridad demostrables frente a ataques.
- Opera a nivel de caracter sobre vocabularios definidos en vocab_meta.json: cualquier caracter fuera de ese vocabulario no esta soportado.
- Repositorio sin descargas ni validacion comunitaria (0 descargas, 0 likes), por lo que no hay evidencia independiente de funcionamiento.
- Requiere el codigo externo encryption.py (clase NeuralCipherEngine) para carga e inferencia; no se ha verificado su disponibilidad en la informacion recibida.
- Riesgo de alucinacion en la reconstruccion reverse: no hay datos de tasa de error al recuperar el token original.

## Enlaces
- Hugging Face: https://huggingface.co/joo0112/DeepObfusCode
- Repositorio del proyecto con encryption.py: no disponible en la informacion recibida
- Paper: no disponible
- Blog o demo: no disponible
