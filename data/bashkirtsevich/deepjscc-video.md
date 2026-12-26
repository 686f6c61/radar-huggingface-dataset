# bashkirtsevich/deepjscc-video

## Resumen

Deep Wavelet-JSCC + WOFDM es un módem neuronal analogico de video desarrollado por el usuario bashkirtsevich y publicado en Hugging Face. Su objetivo es transmitir video por radiofrecuencia sin flujo de bits digital: en lugar de codificar con H.264/H.265 y enviar paquetes con CRC, el modelo transforma cada fotograma RGB de 256x256 en 1024 simbolos I/Q complejos continuos que se modulan directamente sobre la portadora.

La propuesta combina dos componentes: un generador JSCC profundo que comprime el fotograma I en el dominio de pixeles con una relacion de compresion de 192:1, y un codec de fotogramas P basado en ondiculas 2D sym4 con decaimiento de alta frecuencia de 0,90, organizados en GOP de 3 fotogramas [I, P, P]. La capa fisica emplea WOFDM con ondiculas sym4 de 5 niveles, que segun el autor reduce el PAPR a 6,99 dB frente a los 15,13 dB de un OFDM con IFFT, y aporta proteccion desigual de errores auto-organizada.

El modelo resulta relevante para investigacion en comunicaciones semanticas y Deep JSCC, donde interesa evaluar esquemas de transmision extremo a extremo sobre hardware SDR real. El autor reporta pruebas a 5,8 GHz con un HackRF One y un receptor LibreSDR a 32,6 FPS sobre una RTX 2080 Super, lo que sitúa el proyecto en el terreno de la demonstrracion experimental mas que en el de un modelo de lenguaje o vision de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modem neuronal Deep JSCC con capa fisica WOFDM (ondiculas sym4, 5 niveles) y codec de video GOP [I, P, P] |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (entrada: fotogramas RGB de 256x256; salida: 1024 simbolos I/Q complejos) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo no linguistico) |
| Licencia | MIT |
| Formato de pesos | safetensors (cargados desde PyTorch; repositorio de 0,1 GB) |

## Arquitectura y entrenamiento

El pipeline de video utiliza un GOP de 3 fotogramas [I, P, P]. El fotograma I se procesa con `DeepJSCC_Generator`, que opera en el dominio de pixeles y mapea cada fotograma RGB de 256x256x3 a 1024 simbolos I/Q complejos con forma [8, 16, 16], lo que equivale a una compresion de 192:1. Los fotogramas P se codifican con `PFrameWaveletCodec`, que trabaja en el dominio de ondiculas 2D sym4 aplicando un factor de decaimiento de 0,90 en las componentes de alta frecuencia.

La capa fisica WOFDM emplea ondiculas sym4 con 5 niveles de descomposicion y, segun la model card, reduce el PAPR a 6,99 dB frente a los 15,13 dB de un esquema IFFT-OFDM, ademas de proporcionar proteccion desigual de errores auto-organizada. No se dispone de informacion sobre el conjunto de datos de entrenamiento, el numero de tokens o muestras, la funcion de perdida ni si se emplearon tecnicas de ajuste fino como RLHF o DPO. Tampoco se detalla si la decodificacion es conjunta o separada entre transmisor y receptor.

## Capacidades

- Compresion neuronal de video: transforma fotogramas RGB de 256x256 en 1024 simbolos I/Q complejos con relacion 192:1.
- Codificacion de video con estructura GOP [I, P, P] mediante generador en dominio de pixeles y codec en dominio de ondiculas.
- Modulacion WOFDM con ondiculas sym4 de 5 niveles y proteccion desigual de errores auto-organizada.
- Reduccion de PAPR hasta 6,99 dB, frente a 15,13 dB de un OFDM con IFFT.
- Transmision analogica sin flujo de bits, sin codecs H.264/H.265 y sin sumas de comprobacion CRC.
- Inferencia a 15 FPS en el formato de video declarado y 32,6 FPS medidos en la configuracion SDR reportada.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues, al no ser un modelo linguistico.

## Casos de uso

- Investigacion en comunicaciones semanticas: permite reproducir y comparar esquemas Deep JSCC frente a codificacion digital clasica sobre un canal RF de 2,0 MHz, midiendo SDR y PAPR con pesos safetensors ya entrenados.
- Demostracion de enlace de video analogico con SDR: el pipeline se ha probado a 5,8 GHz con HackRF One como transmisor y LibreSDR como receptor, lo que facilita montar una prueba de concepto de video inalambrico sin pila de protocolos digital.
- Evaluacion de capas fisicas WOFDM: los 6,99 dB de PAPR permiten estudiar el impacto de la reduccion de picos en amplificadores de potencia y en la eficiencia energetica del enlace.
- Prototipado de sistemas de video de baja tasa: con 1024 simbolos por fotograma a 15 FPS, el modelo sirve para explorar transmision de video en canales estrechos donde un codec digital convencional tendria dificultades.
- Banco de pruebas para proteccion desigual de errores: la UEP auto-organizada de WOFDM se puede evaluar frente a esquemas de FEC digital en condiciones de bajo SNR.
- Docencia y formacion en Deep JSCC: el repositorio de 0,1 GB y el script `inference_demo.py` permiten cargar ambos pesos safetensors y observar el flujo completo desde fotograma RGB hasta simbolos I/Q.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Los unicos datos cuantitativos reportados por el autor son el PAPR de 6,99 dB frente a 15,13 dB de IFFT-OFDM, la relacion de compresion de 192:1, el rendimiento de 32,6 FPS sobre RTX 2080 Super a 5,8 GHz y el formato de video de 256x256 a 15 FPS.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 0,1 GB, pero no se detalla el desglose entre pesos del generador y del codec de fotogramas P.
- GPU recomendadas: el autor reporta 32,6 FPS sobre una RTX 2080 Super; no se especifican otras GPU probadas.
- Cabe en GPU de consumo: si, segun la prueba del autor con RTX 2080 Super; no hay datos para GPU integradas ni para modelos inferiores.
- Opciones de despliegue: PyTorch como libreria declarada; el autor indica ejecutar `python inference_demo.py` para cargar ambos pesos safetensors. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: 32,6 FPS medidos en RTX 2080 Super con enlace SDR a 5,8 GHz; el formato de video declarado es de 15 FPS. No hay datos de latencia extremo a extremo.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de Deep JSCC de video ni resultados frente a codecs digitales.

## Limitaciones y advertencias

- Modelo de investigacion experimental: no es un modelo de lenguaje ni de vision general, por lo que no admite prompts, tool calling ni razonamiento.
- Resolucion y tasa fijas: el pipeline esta definido para fotogramas de 256x256 a 15 FPS y un GOP de 3 fotogramas; no se documenta soporte para otras resoluciones o tasas.
- Ausencia de documentacion de entrenamiento: no se detallan dataset, funcion de perdida ni protocolo de evaluacion, lo que dificulta reproducir o auditar el comportamiento.
- Dependencia de hardware SDR: los resultados de 32,6 FPS a 5,8 GHz corresponden a una configuracion concreta (HackRF One y LibreSDR); el rendimiento puede variar con otro hardware o condiciones de canal.
- Sin metricas de calidad de reconstruccion: no se publican PSNR, SSIM ni SDR por SNR, por lo que no es posible valorar la fidelidad visual del video transmitido.
- Licencia MIT: permite uso comercial y modificacion con atribucion y sin garantia; conviene revisar el aviso de licencia del autor en el repositorio.
- Riesgo de alucinacion: no aplica en el sentido linguistico, pero al ser un sistema analogico sin CRC no existe deteccion ni correccion digital de errores en recepcion, de modo que las degradaciones de canal se traducen directamente en artefactos visuales.
- Cero descargas y cero likes en el momento de la consulta: el proyecto no cuenta con validacion externa de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/bashkirtsevich/deepjscc-video
- Repositorio de codigo, paper o blog del autor: no disponible en la informacion proporcionada.
