# jimmycarter/moss-image-360

## Resumen

`jimmycarter/moss-image-360` es un ajuste fino de rango completo (full-rank finetune) del modelo de difusion texto-a-imagen `OpenMOSS-Team/MOSS-Image-Base`, especializado en la generacion de panoramas equirectangulares de 360 grados: imagenes con relacion de aspecto 2:1 cuyos bordes izquierdo y derecho deben coincidir de forma continua, con resoluciones de hasta 4096x2048. Los prompts son descripciones de escenas en lenguaje natural, en el mismo estilo que acepta la base MOSS-Image, lo que permite reutilizar los flujos de trabajo existentes sin cambiar la formulacion de las instrucciones.

El modelo se publica bajo licencia Apache 2.0, con pesos en safetensors y compatible con la libreria Diffusers (pipeline text-to-image). El repositorio ocupa 51,0 GB y fue creado el 22 de noviembre de 2026, con la ultima actualizacion el 16 de diciembre de 2026. Segun la model card, se trata de un trabajo en curso: el checkpoint publicado corresponde a la epoca 5 (paso 22519), tras unos 180.152 ejemplos de entrenamiento, y la calidad de la costura de union (wrap seam) se declara como el principal problema abierto.

Su relevancia actual radica en cubrir un hueco poco atendido por los modelos generalistas de difusion: la generacion nativa de panoramicas 360 sin postprocesado de costuras, algo necesario para visores de realidad virtual, entornos inmersivos y fondos de gigapixel para motores 3D. La model card incluye comparativas visuales frente al modelo base con la misma semilla, el mismo prompt y los mismos ajustes de muestreo (50 pasos, CFG 3, shift 5, layer skip 22 en la rama negativa), variando unicamente el transformer.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion texto-a-imagen tipo transformer (hereda la arquitectura de MOSS-Image-Base); arquitectura exacta no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (no aplica en sentido estricto; ventana de prompt no especificada) |
| Resolucion de salida | Hasta 4096x2048, relacion 2:1 (equirectangular 360) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors sin cuantizar; las variantes GGUF/FP8 no estan documentadas) |
| Idiomas soportados | no disponibles (prompts en lenguaje natural; la model card describe los ejemplos en ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria diffusers) |
| Tamano del repositorio | 51,0 GB |
| Modelo base | OpenMOSS-Team/MOSS-Image-Base |
| Tipo de ajuste | Full-rank finetune del transformer (el resto de componentes se mantienen) |
| Pipeline | text-to-image |

## Arquitectura y entrenamiento

El modelo no introduce una arquitectura nueva: es un ajuste fino de rango completo de `OpenMOSS-Team/MOSS-Image-Base`, un modelo de difusion texto-a-imagen compatible con Diffusers. Segun la model card, en las comparativas solo cambia el transformer entre el modelo base y el finetune, manteniendo identicos la semilla, el prompt, el sampler (50 pasos, CFG 3, shift 5, layer skip 22 en la rama negativa) y el resto del pipeline. No se documentan en la informacion disponible detalles sobre el tipo de atencion, el VAE, el codificador de texto ni la composicion del dataset de la base.

El entrenamiento del finetune se ha realizado sobre imagenes equirectangulares 2:1 (hasta 4096x2048) con prompts de escenas naturales, urbanas y paisajisticas. En el momento de publicar el README se han procesado aproximadamente 180.152 muestras, correspondientes a la epoca 5 (paso 22519). No se especifican en la informacion disponible el numero total de tokens de imagen, la distribucion del dataset, ni si hubo fases de RLHF o DPO; al tratarse de un modelo de difusion, estos mecanismos no son los habituales en su entrenamiento.

La innovacion practica del finetune es el objetivo de continuidad angular: se evalua la calidad de la union con una metrica propia llamada "seam ratio", calculada sobre un recorte de 1024x1024 que lleva los bordes izquierdo y derecho de la panoramica al centro de la ventana. En los ejemplos publicados, esta metrica mejora en algunos casos (por ejemplo, de 12,51 a 2,83 en una escena de lago alpino), pero empeora ligeramente en otros (de 2,16 a 2,27 en un bosque de secuoyas y de 3,31 a 3,54 en un salar al atardecer), lo que confirma que la continuidad del borde sigue siendo un problema abierto.

## Capacidades

- Generacion texto-a-imagen de panoramicas equirectangulares de 360 grados en relacion 2:1, hasta 4096x2048.
- Acepta prompts en lenguaje natural extensos y descriptivos (escena, iluminacion, composicion, objetos), al estilo de MOSS-Image.
- Control fino del muestreo por parametros del sampler (pasos, CFG, shift, layer skip de la rama negativa), segun los ajustes documentados en las comparativas.
- Reproducibilidad mediante semilla fija, util para comparar directamente con el modelo base.
- Compatible con la libreria Diffusers y el pipeline text-to-image.
- Costuras de union (wrap seam) izquierda-derecha conceptualmente alineadas para visionado en 360, aunque con calidad variable (ver limitaciones).
- Capacidades de tool calling, agentes, razonamiento multi-paso, vision a la entrada, audio o modo thinking: no disponibles (no es un modelo de lenguaje ni multimodal de entrada; es un generador de imagenes).

## Casos de uso

- Fondos inmersivos para visores de realidad virtual: el modelo produce directamente panoramicas 2:1 de hasta 4096x2048 que se convierten en esferas equirectangulares para Oculus, Apple Vision Pro o WebXR, evitando el paso de afinado de costuras de panoramicas generadas en plano.
- Prototipado de entornos para motores 3D: generar cielos equirectangulares (HDRI de apariencia fotografica, no fisicamente calibrados) que se aplican a skyboxes en Unity o Unreal para previsualizar la iluminacion de una escena antes de producir el entorno final.
- Previsualizacion arquitectonica y de paisajismo: con prompts descriptivos largos (iluminacion, materiales, vegetacion, hora del dia), obtener panoramas del entorno que rodea a una instalacion o recorrido antes de renderizars con motor fisico.
- Creacion de contenido para plataformas 360 (YouTube VR, Facebook 360): generar panoramas completas que cumplen la relacion 2:1 exigida por las plataformas sin recortes ni estirados manuales.
- Investigacion en generacion panoramica: el repositorio incluye comparativas sistematicas base frente a finetune con la misma semilla y prompts, y una metrica reproducible (seam ratio) sobre el recorte de union; es un punto de partida documentado para estudiar la continuidad angular en modelos de difusion.
- Generacion de escenarios de gran formato para narrativa o videojuegos: la resolucion objetivo de 4096x2048 permite fondos de pantalla completos a pantalla panaromica o materiales de fondo para escenas de gran angular sin reescalado.
- Ajuste adicional o continuacion del finetune: al ser Apache 2.0 y estar en safetensors, se puede partir de este checkpoint para continuar el entrenamiento con datos propios (por ejemplo, mas ejemplos del dominio de interes) o bien integrarlo en pipelines Diffusers existentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandarizados (FID, CLIP-score, MMLU, HumanEval, GSM8K ni equivalentes) en la informacion disponible. La unica metrica objetiva documentada es la "seam ratio" sobre recortes de union de 1024x1024, comparando el modelo base con el finetune con la misma semilla, prompt y ajustes de muestreo:

| Ejemplo (4096x2048) | Seam ratio MOSS-Image-Base | Seam ratio finetune | Comentario |
|---|---|---|---|
| Redwood trail (naturaleza) | 2,16 | 2,27 | Ligeramente peor en el finetune |
| Salt flat sunset (naturaleza) | 3,31 | 3,54 | Ligeramente peor en el finetune |
| Alpine lake jetty (naturaleza) | 12,51 | 2,83 | Mejora marcada en el finetune |
| Tokyo night street (urbano) | no disponible en el extracto | no disponible en el extracto | Ejemplo incluido en la model card sin valores en el fragmento disponible |

La metrica apenas cubre costura y comparativa visual; no se proporcionan medidas de calidad de la imagen en el resto del fotograma, tiempo de inferencia ni consumo de VRAM.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia orientativa, el repositorio de pesos ocupa 51,0 GB en safetensors, lo que sugiere que la carga completa en precision de publicacion supera con holgura las GPUs de consumo; las cifras exactas por precision y cuantizacion no estan documentadas.
- GPUs recomendadas: no disponibles. No se indican GPU de referencia (A100, H100, RTX 4090 u otras) ni se documenta si la generacion a 4096x2048 requiere tension de memoria o troceado.
- ¿Cabe en GPU de consumo? No disponible. Con un repo de 51,0 GB, la carga completa sin cuantizar o sin offload no es viable en GPUs de consumo actuales (24 GB o menos); no se publican variantes cuantizadas (GGUF, FP8) ni comprobaciones en hardware concreto.
- Opciones de despliegue: Diffusers (es la libreria declarada, con pipeline text-to-image). No se documentan integraciones con vLLM, Ollama, TGI, ComfyUI ni llama.cpp (este ultimo no aplica a un modelo de difusion safetensors).
- Latencia y throughput estimados: no disponibles. Las pruebas visuales de la model card usan 50 pasos con CFG 3, shift 5 y layer skip 22, pero no se publica tiempo por imagen ni requisitos de memoria en funcion de la resolucion.

## Comparativa con modelos similares

| Modelo | Tipo | Resolucion / relacion | Ajuste | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `jimmycarter/moss-image-360` | Difusion texto-a-imagen | Hasta 4096x2048, 2:1 equirectangular | Full-rank finetune sobre MOSS-Image-Base, epoca 5 (paso 22519), 180.152 muestras | Apache 2.0 | Hugging Face (0 descargas, 6 likes en la fecha de la ficha) |
| `OpenMOSS-Team/MOSS-Image-Base` | Difusion texto-a-imagen | No especificada en la informacion disponible | Modelo base | No disponible en el extracto | Hugging Face; es el modelo base del finetune |
| Otros generadores panoramicos 360 open source | No disponibles | No disponibles | No aplicable | No aplicable | No se han identificado alternativas concretas en la informacion proporcionada |

La comparativa relevante frente a modelos de la misma familia se reduce al modelo base, del que no se documentan parametros ni contexto en el material disponible. La comparativa publicada en la model card se limita a ejemplos cualitativos con la misma semilla y prompt, y a los valores de seam ratio recogidos en la tabla de benchmarks.

## Limitaciones y advertencias

- Estado de trabajo en curso: la model card indica explicitamente que es un "work in progress"; el checkpoint publicado esta en la epoca 5 (paso 22519) y no consta una version final estable.
- Costura de union (wrap seam) sin resolver: es el problema abierto declarado por el autor. La seam ratio empeora en dos de los tres ejemplos con cifras publicadas (2,16 a 2,27 y 3,31 a 3,54), y solo mejora claramente en uno (12,51 a 2,83).
- Sesgos: no se documentan analisis de sesgos en la informacion disponible; al ser un finetune sobre un modelo de difusion general, es previsible que herede sesgos de representacion del modelo base y del dataset de entrenamiento, pero no hay mediciones publicadas.
- Alucinacion / fidelidad a la instruccion: no hay evaluaciones cuantitativas de fidelidad al prompt (CLIP-score u otras); los prompts de ejemplo son descripciones largas y detalladas, y no se reporta comportamiento con prompts breves, negativos o adversarios.
- Limitaciones de idioma: los campos de idiomas figuran como no disponibles; los ejemplos de la model card estan en ingles y no se documenta el rendimiento con prompts en castellano u otros idiomas.
- Restricciones de licencia: Apache 2.0, con uso comercial permitido siempre que se cumplan las condiciones de la licencia (atribucion y conservacion del aviso). El modelo base tambien debe cumplir su propia licencia, no verificada en la informacion proporcionada.
- Caveats de produccion: no se publican datos de latencia, VRAM ni rendimiento por resolucion, ni variantes cuantizadas; el repositorio de 51,0 GB y la generacion a 4096x2048 implican infraestructura de memoria considerable, pero no cuantificada. El bajo numero de descargas (0) y de likes (6) indica una validacion comunitaria todavia minima.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jimmycarter/moss-image-360
- Modelo base: https://huggingface.co/OpenMOSS-Team/MOSS-Image-Base
- Paper asociado (referencia arXiv segun tags): arxiv.org/abs/2610.23374 (no verificado en la informacion disponible)
