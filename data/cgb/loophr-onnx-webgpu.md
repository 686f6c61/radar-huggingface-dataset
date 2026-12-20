# cgb/LoopHR-ONNX-WebGPU

## Resumen

LoopHR-ONNX-WebGPU es una conversion independiente a formato ONNX de los componentes del sistema LoopHR, una tecnica de refinamiento de imagen basada en un modelo de difusion con arquitectura DiT (Diffusion Transformer) y un codificador de texto FLAN-T5 Large. El modelo lo publica el usuario cgb y esta pensado para integrarse en pipelines de imagen como FreeGen y ShareMyAI, ejecutandose en navegador mediante WebGPU.

El repositorio no contiene un modelo autonomo de generacion de imagenes, sino un conjunto de etapas ONNX (tokenizador, encoder, bucle de refinamiento y decoder) que un sampler externo debe orquestar. Las ventanas de trabajo son fijas de 512x512 pixeles en formato NCHW, con pesos grandes almacenados en FP16 y convertidos a FP32 para inferencia. El repo ocupa 1,2 GB y se distribuye bajo una licencia combinada MIT y Apache 2.0.

Su relevancia radica en que permite ejecutar refinamiento de imagen de alta resolucion en el navegador sin depender de infraestructura de servidor, aunque la calidad final y el rendimiento dependen del dispositivo y del sampler que lo integre.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (Diffusion Transformer) B/16 combinado con encoder FLAN-T5 Large; conversion ONNX |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 256 posiciones de tokenizacion para el encoder de texto; ventana de imagen fija de 512x512 |
| Tipos de cuantizacion | FP16 para pesos grandes, convertidos a FP32 en inferencia; ONNX opset 17 |
| Idiomas soportados | no disponible |
| Licencia | MIT (Looped-DiT B/16 EMA y LoopHR) y Apache 2.0 (FLAN-T5 Large) |
| Formato de pesos | ONNX (flan.onnx, encode.onnx, loop.onnx, decode.onnx) |

## Arquitectura y entrenamiento

El sistema combina dos modelos base. Por un lado, sensenova/Looped-DiT-B16 (variante EMA), un Diffusion Transformer de parche 16 que implementa el mecanismo de bucle compartido de LoopHR para refinar la imagen en iteraciones sucesivas. Por otro, google/flan-t5-large, usado como codificador de texto en una conversion solo-encoder con tokenizacion a 256 posiciones.

El pipeline consta de cuatro etapas: tokenizacion y ejecucion de flan.onnx con ids int32 y mascara; encode.onnx sobre una ventana RGB de 512x512 en NCHW escalada a [-1,1] junto con el embedding del prompt y la mascara, construyendo ambas ramas de guia; loop.onnx, que recibe imagen y texto y ejecuta dos iteraciones compartidas por llamada, usando la puntuacion de convergencia condicional para seleccionar ventanas adicionales; y decode.onnx para la prediccion guiada con escala 5. No hay fine-tuning: los pesos solo se han convertido y redondeado.

## Capacidades

- Refinamiento de imagen por ventanas de 512x512 con guia textual (prompt embedding).
- Generacion de detalle adicional sobre imagenes existentes mediante iteraciones de bucle compartido.
- Puntuacion de convergencia condicional para decidir que ventanas requieren mas iteraciones.
- Ejecucion en navegador mediante WebGPU y ONNX Runtime.
- Integracion como componentes en samplers externos que gestionan ruido, calendario de refinamiento, ventanas solapadas y guia de frecuencia.
- No incluye generacion de texto ni capacidades conversacionales; FLAN-T5 se usa unicamente como encoder.

## Casos de uso

- Refinamiento de imagenes en el navegador: un editor web puede cargar las etapas ONNX y aplicar LoopHR sobre una imagen del usuario sin enviar datos a un servidor, usando WebGPU para acelerar encode, loop y decode.
- Pipelines de generacion de imagen en cliente: integrado en FreeGen o ShareMyAI, el sampler externo gestiona el ruido inicial y delega en estas etapas el refinamiento iterativo de cada ventana de 512x512.
- Aumento de detalle en fotografias de producto: aplicar varias llamadas a loop.onnx sobre ventanas seleccionadas por la puntuacion de convergencia para mejorar texturas y bordes en zonas concretas.
- Prototipado de investigacion sobre diffusion transformers: al estar separadas las etapas encode, loop y decode, permite experimentar con el numero de iteraciones (dos frente a cuatro) y comparar con la implementacion PyTorch de referencia.
- Demos educativas de WebGPU: el repo sirve para mostrar como se ejecuta un pipeline de difusion por etapas en el navegador con ONNX opset 17.
- Restauracion ligera de imagenes de baja resolucion: reescalar y refinar por ventanas solapadas, aceptando que el sampler debe recomponer los pixeles finales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el repo pesa 1,2 GB en FP16, por lo que la huella en memoria depende del sampler y del numero de ventanas simultaneas.
- GPU recomendadas: no disponibles; el autor indica que la compatibilidad con navegador, el rendimiento y la calidad dependen del dispositivo y del sampler.
- Cabe en GPU de consumo: previsiblemente si, al tratarse de pesos FP16 de 1,2 GB, pero no hay datos confirmados en la informacion proporcionada.
- Opciones de despliegue: ONNX Runtime con WebGPU en navegador; ONNX Runtime en CPU para comprobaciones (el autor menciona verificaciones en CPU comparando una ventana con dos y cuatro bucles frente a PyTorch).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto / ventana | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LoopHR-ONNX-WebGPU | Etapas ONNX de refinamiento (DiT + FLAN-T5 encoder) | no disponible | 256 tokens texto; 512x512 imagen | MIT + Apache 2.0 | Hugging Face (cgb) |
| sensenova/Looped-DiT-B16 | Diffusion Transformer base | no disponible | no disponible | MIT | Hugging Face |
| google/flan-t5-large | Encoder-decoder de texto | no disponible | no disponible | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo autonomo: requiere un sampler externo que gestione ruido, calendario de refinamiento, ventanas solapadas, guia de frecuencia y pixeles finales.
- El detalle generado puede alterar texto y rostros; el autor advierte explicitamente de no usarlo como evidencia.
- La calidad y el rendimiento dependen del dispositivo y del sampler, sin garantias de compatibilidad en navegador.
- No hay datos de idiomas soportados ni de sesgos conocidos.
- La licencia es combinada (MIT para Looped-DiT y LoopHR, Apache 2.0 para FLAN-T5); hay que respetar ambas condiciones en uso comercial.
- El repositorio tiene 0 descargas y 0 likes, por lo que no hay validacion comunitaria del funcionamiento.
- Los pesos solo se han convertido y redondeado, sin fine-tuning, lo que limita cualquier mejora respecto al modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/cgb/LoopHR-ONNX-WebGPU
- Repositorio LoopHR: https://github.com/YeyingLab/LoopHR/tree/71b0b9992c3dc4abeb1ff97ee51a70b949cdd810
- Paper LoopHR: https://arxiv.org/abs/2612.09152
- Modelo base Looped-DiT B/16: https://huggingface.co/sensenova/Looped-DiT-B16/tree/7436a1994bc9d0d8d176525d0dad2be458fbe4df
- Modelo base FLAN-T5 Large: https://huggingface.co/google/flan-t5-large/tree/0613663d0d48ea86ba8cb3d7a44f0f65dc596a2a
