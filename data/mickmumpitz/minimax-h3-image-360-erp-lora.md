# mickmumpitz/MiniMax-H3-Image-360-ERP-LoRA

## Resumen

MiniMax-H3-Image-360-ERP-LoRA es un adaptador LoRA desarrollado por el usuario mickmumpitz para el modelo de difusion MiniMax-H3-Image. Su funcion concreta es convertir una unica fotografia en un panorama equirectangular de 360 grados (relacion de aspecto 2:1) mediante outpainting: la imagen original se proyecta sobre un lienzo 2:1 y el LoRA rellena el resto del lienzo, que se marca en verde solido, manteniendo el horizonte nivelado y haciendo coincidir los bordes izquierdo y derecho para que el resultado sea continuo en cualquier visor de 360 grados.

El adaptador se entrena con 798 panoramas equirectangulares emparejados con lienzos verdes que conservan una vista en perspectiva, con 28 panoramas adicionales reservados para evaluacion. Tiene rango 16, 800 pasos de entrenamiento y un tamano de 148 MB, y se ha entrenado sobre los tres primeros de los seis pasos destilados del modelo base, por lo que debe aplicarse solo en los pasos 1 a 3 del muestreo.

Es relevante porque resuelve un caso de uso muy especifico y dificil de cubrir con modelos generativos generales: la generacion de panoramas 360 coherentes a partir de una sola foto de referencia, algo util para flujos de trabajo de localizaciones, entornos virtuales y produccion audiovisual. El autor lo integra en el flujo H3R-360 del H3R Realism Pack, donde una foto de un lugar se convierte en un panorama y de ahi en vistas de camara que comparten una misma localizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre modelo de difusion MiniMax-H3-Image |
| Parametros totales | No disponible (adaptador de 148 MB, rango 16) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible para el LoRA; el modelo base se distribuye en int8 convrot y fp16 |
| Idiomas soportados | No disponible (modelo de imagen; instrucciones en ingles) |
| Licencia | minimax-h3-image-community-license-agreement (modelo derivado) |
| Formato de pesos | safetensors (`minimax_h3_image_360_erp_outpaint_lora_v1.safetensors`) |

## Arquitectura y entrenamiento

El LoRA se monta sobre MiniMax-H3-Image, un modelo de difusion para edicion y generacion de imagenes con condicionamiento tipo image-to-image. El adaptador se entrena con ostris/ai-toolkit usando el lienzo como referencia de edicion (Picture 1). La configuracion de entrenamiento es: rango 16, learning rate 3e-5, optimizador adamw8bit, acumulacion de gradiente 4, resolucion 1408 x 704 y 800 pasos. Se entrena exclusivamente sobre los tres primeros de los seis pasos destilados del modelo base, de ahi que en inferencia se aplique solo en los pasos 1 a 3 y se continue con el modelo base sin LoRA en los pasos 4 a 6.

El dataset consta de 798 panoramas equirectangulares, cada uno emparejado con un lienzo verde que conserva una vista en perspectiva de la escena, mas 28 panoramas reservados para evaluacion. El texto de instruccion sigue la redaccion del LoRA de outpainting ERP de nomadoor y se acompana, en un tercio de los pares, de una frase descriptiva de la escena. En la evaluacion con 8 imagenes (6 panoramas reservados y 2 fotos generadas), el LoRA relleno el lienzo por completo en las 8, mientras que el modelo base con la misma instruccion no relleno ninguna.

## Capacidades

- Outpainting de una foto a panorama equirectangular 360 grados en formato 2:1 (ERP).
- Mantenimiento del horizonte nivelado y coincidencia de los bordes izquierdo y derecho para que el panorama cierre sin costura.
- Conservacion de la posicion de la foto original dentro del lienzo 2:1.
- Relleno de areas marcadas en verde solido (#00ff00) segun la instruccion de texto y una frase de escena.
- Modo unico foto a 360: no dispone de modo texto a 360; sin lienzo de referencia como imagen de edicion no produce resultados utiles.
- Integracion en ComfyUI mediante nodos estandar y un nodo de CPU para construir el lienzo.
- Condicionamiento mediante `MiniMaxH3ImageConditioning` con el lienzo como `image_1`, CFG 1 y `ConditioningZeroOut` como negativo.
- Muestreo con 6 pasos, `euler_ancestral` / `simple`, `BasicScheduler` y `SplitSigmas` en el paso 3.
- Soporte de instrucciones en ingles con una frase de escena adicional para mejorar el relleno en fotos pequenas o interiores.

## Casos de uso

- Generacion de localizaciones 360 para produccion audiovisual: a partir de una foto de un castillo, un templo o un puerto, el LoRA produce un panorama equirectangular completo que se puede abrir en cualquier visor 360 y del que se extraen vistas de camara con una localizacion coherente entre planos.
- Entornos virtuales y escenarios de videojuego: una foto de referencia de un entorno real se convierte en un panorama 2:1 que sirve como skybox o fondo equirectangular para motores 3D, manteniendo el horizonte nivelado.
- Creacion de fondos para realidad virtual y experiencias inmersivas: el panorama resultante se carga directamente en visores VR que esperan proyeccion equirectangular, sin necesidad de postprocesado de costuras.
- Flujos de trabajo de ComfyUI con edicion image-to-image: el LoRA se inserta en un grafo con `MiniMaxH3ImageConditioning`, `BasicScheduler`, `SplitSigmas`, `SamplerCustomAdvanced` y `DisableNoise`, aplicando el adaptador en los pasos 1 a 3 y el modelo base en los pasos 4 a 6.
- Prototipado rapido de escenas para previsualizacion: con una sola foto de un lugar se obtiene un panorama completo en 6 pasos de muestreo a 1408 x 704, adecuado para previsualizar localizaciones antes de rodar o modelar.
- Ampliacion de fotografias existentes a cobertura total: fotos con un campo de vision reducido (por ejemplo 75 grados en un still 16:9) se proyectan sobre el lienzo y el LoRA rellena el resto, siempre que la foto cubra al menos aproximadamente el 5 % del lienzo.
- Generacion de panoramas para documentacion de espacios interiores: el autor recomienda anadir una frase que describa la habitacion, lo que mejora el relleno en fotos pequenas o de interior.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica evaluacion reportada por el autor es cualitativa: en 8 imagenes de evaluacion (6 panoramas reservados y 2 fotos generadas), el LoRA relleno el lienzo por completo en las 8, frente a 0 de 8 con el modelo base usando la misma instruccion.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; depende del modelo base MiniMax-H3-Image y de la precision elegida (int8 convrot o fp16). El LoRA en si ocupa 148 MB.
- GPU recomendadas: no disponible. El modelo base se distribuye en precisiones int8 convrot y fp16, lo que sugiere que la version int8 reduce los requisitos frente a fp16.
- Cabe en GPU de consumo: no disponible; no se especifica en la informacion proporcionada.
- Opciones de despliegue: ComfyUI 0.45.0 o superior, con nodos estandar para el muestreo y un nodo de CPU para construir el lienzo. Libreria `minimax-h3`. No se mencionan vLLM, llama.cpp, Ollama ni TGI (son herramientas de texto, no aplicables a este modelo de imagen).
- Latencia y throughput estimados: no disponibles. El muestreo son 6 pasos a 1408 x 704 con `euler_ancestral` / `simple`, con el LoRA activo en los pasos 1 a 3.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniMax-H3-Image-360-ERP-LoRA | LoRA de outpainting 360 sobre MiniMax-H3-Image | Adaptador de 148 MB, rango 16 | No disponible | minimax-h3-image-community-license-agreement | Hugging Face (mickmumpitz) |
| MiniMax-H3-Image (base) | Modelo de difusion image-to-image | No disponible | No disponible | minimax-h3-image-community-license-agreement | Hugging Face (MiniMaxAI, Comfy-Org) |
| LoRA de outpainting ERP de nomadoor | LoRA de outpainting ERP (referencia de redaccion de instruccion) | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos comparativos de rendimiento cuantitativo entre estas alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- El relleno es un lugar plausible, no el lugar real: el panorama generado no reproduce fielmente la escena fuera de la foto original.
- El area de la foto se redibuja, no se pega, por lo que los detalles pequenos dentro de la foto pueden cambiar.
- El polo inferior del panorama puede mostrar patrones de remolino o anillos.
- No existe modo texto a 360: sin un lienzo como referencia de edicion el LoRA no produce resultados utiles.
- Se recomienda trabajar a 1408 x 704 (tamano de entrenamiento) y ampliar despues; una foto que cubra menos de aproximadamente el 5 % del lienzo es un caso debil.
- Si queda verde residual (normalmente una banda en la parte superior), hay que cambiar la semilla.
- Para ampliacion por tiles, hay que envolver los bordes izquierdo y derecho en un margen antes y recortarlo despues para mantener la costura limpia.
- La licencia es minimax-h3-image-community-license-agreement y el LoRA es un modelo derivado de MiniMax-H3-Image; hay que revisar los terminos del acuerdo antes de uso comercial.
- El LoRA solo debe aplicarse en los pasos 1 a 3 del muestreo; usarlo en los pasos 4 a 6 no forma parte del entrenamiento.
- Requiere ComfyUI 0.45.0 o superior y los modelos del base (diffusion model, text encoder qwen3vl_32b_minimax_h3 y VAE) de Comfy-Org/MiniMax-H3-Image.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado en diciembre de 2026; es un adaptador reciente sin validacion comunitaria amplia.

## Enlaces

- Hugging Face: https://huggingface.co/mickmumpitz/MiniMax-H3-Image-360-ERP-LoRA
- Modelo base MiniMaxAI: https://huggingface.co/MiniMaxAI/MiniMax-H3-Image
- Modelo base Comfy-Org: https://huggingface.co/Comfy-Org/MiniMax-H3-Image
- Licencia: https://huggingface.co/MiniMaxAI/MiniMax-H3-Image/blob/main/LICENSE
- Entrenador ai-toolkit: https://github.com/ostris/ai-toolkit
