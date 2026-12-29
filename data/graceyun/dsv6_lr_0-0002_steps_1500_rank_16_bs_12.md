# graceyun/dsv6_lr_0.0002_steps_1500_rank_16_bs_12

## Resumen

`graceyun/dsv6_lr_0.0002_steps_1500_rank_16_bs_12` es un adaptador LoRA de tipo DreamBooth entrenado sobre el modelo de difusion `black-forest-labs/FLUX.1-dev` para la generacion de imagenes texto-a-imagen con un estilo visual muy concreto: iconos de pixel art de 16 bits, minimalistas y sobre fondo blanco. Lo publica el usuario `graceyun` en Hugging Face el 28 de diciembre de 2026, con 0 descargas y 0 interacciones en el momento de la consulta, y un tamano de repositorio de 1,7 GB.

El adaptador no es un modelo autonomo: se carga sobre FLUX.1-dev mediante `load_lora_weights` de la libreria `diffusers`, por lo que hereda la arquitectura, los requisitos de VRAM y la licencia del modelo base. El nombre del repositorio codifica los hiperparametros del entrenamiento: learning rate de 0,0002, 1500 pasos, rango LoRA 16 y batch size 12. La activacion se controla con una frase disparadora ("a PXCON, a 16-bit pixel art icon in a minimalist style, on a white background").

Su relevancia es limitada pero practica: sirve para evaluar un ajuste fino recien publicado de FLUX.1-dev orientado a activos graficos de videojuegos retro, y como ejemplo reproducible de la receta DreamBooth de `diffusers` para Flux. La model card es la plantilla generada automaticamente por el script de entrenamiento y conserva secciones `TODO` sin completar, por lo que no hay documentacion del dataset ni de limitaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre FLUX.1-dev, modelo de difusion texto-a-imagen (no se detalla la arquitectura interna del base en la informacion disponible) |
| Parametros totales | No disponible (rango LoRA 16; el repo ocupa 1,7 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no aplica a un modelo de difusion) |
| Tipos de cuantizacion | No disponible (los pesos se distribuyen en safetensors; la cuantizacion depende del base FLUX.1-dev) |
| Idiomas soportados | No disponible (prompts en ingles segun los ejemplos de la model card) |
| Licencia | other (remite a la licencia de FLUX.1-dev) |
| Formato de pesos | safetensors (`pytorch_lora_weights.safetensors`), compatible con `diffusers` |
| Modelo base | black-forest-labs/FLUX.1-dev |
| Libreria | diffusers |
| Pipeline | text-to-image |
| Frase disparadora | `a PXCON, a 16-bit pixel art icon in a minimalist style, on a white background` |
| LoRA en text encoder | No (desactivado: "False") |
| Hiperparametros de entrenamiento | lr 0,0002, 1500 pasos, rank 16, batch size 12 |

## Arquitectura y entrenamiento

Se trata de un adaptador LoRA de rango 16 sobre `black-forest-labs/FLUX.1-dev`, entrenado con la implementacion de DreamBooth del entrenador de Flux en `diffusers` (script `examples/dreambooth/README_flux.md`). El adaptador se aplica al transformador del modelo base; el LoRA del codificador de texto esta desactivado, segun indica la model card. No se especifica sobre que capas concretas se insertaron las matrices de bajo rango ni el peso alfa.

El nombre del repositorio refleja la configuracion del entrenamiento: learning rate 0,0002, 1500 pasos de optimizacion, rango 16 y batch size 12. La unica documentacion de datos es la frase disparadora con el token `PXCON` y las imagenes de ejemplo del widget (un cachorro marron en pixel art); la model card no detalla el numero de imagenes del dataset, la resolucion de entrenamiento, la composicion del conjunto ni si se aplico algun tipo de regularizacion o aumento de datos (las secciones de "Training details" y "Limitations and bias" aparecen como `TODO`).

## Capacidades

- Generacion de imagenes texto-a-imagen en el estilo aprendido: iconos de pixel art de 16 bits, minimalistas y sobre fondo blanco.
- Activacion mediante la frase disparadora que incluye el token `PXCON`; se recomienda usarla de forma literal en el prompt.
- Compatibilidad con el ecosistema `diffusers`: el adaptador se puede cargar, ponderar, fusionar y combinar con otros LoRA de FLUX.1-dev.
- El widget de la model card muestra cuatro salidas para el prompt "a PXCON, a 16-bit pixel art icon of a brown puppy, on a white background", lo que indica coherencia razonable del estilo entre muestras.
- No hay capacidades de razonamiento, codigo, tool calling, agentes, vision ni audio: es exclusivamente un adaptador de generacion de imagenes.
- No se documenta soporte multilingue en los prompts.

## Casos de uso

- Produccion de assets para juegos indie: generar iconos de objetos, criaturas o items en pixel art 16 bits coherentes entre si, usando el token `PXCON` como ancla de estilo, para usarlos como sprites provisionales o definitivos en prototipos.
- Iteracion rapida de concepto visual: dado que el adaptador se carga en FLUX.1-dev sin reentrenar, el equipo de arte puede explorar variantes de un icono (cambiar el sujeto en el prompt manteniendo la frase de estilo) en minutos para validar direcciones antes de encargar arte final.
- Prototipado de UI retro: generar iconos cuadrados sobre fondo blanco listos para incorporar a una interfaz o tienda de activos, con un estilo homogeneo entre todos ellos.
- Demostraciones educativas de DreamBooth sobre Flux: el repositorio sirve como ejemplo real y reproducible de la receta de `diffusers` con unos hiperparametros explicitos (lr, pasos, rank, batch size) para explicar como ajustar un adaptador de bajo rango.
- Pruebas de composicion de LoRA: al no modificar el text encoder, el adaptador se puede combinar con otros LoRA de FLUX.1-dev para evaluar interacciones de estilo y peso en un pipeline de `diffusers`.
- Generacion de material para documentacion tecnica: iconos ilustrativos para guias o README de proyectos, donde se necesita un estilo retro consistente y no una ilustracion realista.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Al ser un LoRA sobre FLUX.1-dev, los requisitos de inferencia son practicamente los del modelo base, no los 1,7 GB del repositorio: el adaptador es ligero respecto al transformador de Flux.
- Inferencia en `bfloat16` con la pipeline completa de FLUX.1-dev requiere de forma tipica del orden de 24 GB de VRAM en las configuraciones habituales; no hay mediciones oficiales en la informacion disponible.
- GPU con VRAM suficiente estimada para el base en precision nativa: A100 40/80 GB o H100 para carga holgada; tarjetas de 24 GB (RTX 3090, RTX 4090) con cuantizacion u offloading.
- No disponible la confirmacion de que quepa en GPU de consumo sin cuantizar; en ese caso se requieren variantes cuantizadas del base (GGUF/NF4) o descarga a CPU, cuyos numeros concretos no estan en la informacion disponible.
- Opciones de despliegue: `diffusers` con `AutoPipelineForText2Image` y `load_lora_weights` (metodo documentado en la model card); para variantes cuantizadas, llama.cpp/Ollama/ComfyUI sobre el base, aunque no estan listadas en el repositorio.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| graceyun/dsv6_lr_0.0002_steps_1500_rank_16_bs_12 | LoRA DreamBooth para FLUX.1-dev (pixel art 16 bits) | LoRA rank 16; repo 1,7 GB | No aplica | other (hereda FLUX.1-dev) | Hugging Face, 0 descargas |
| black-forest-labs/FLUX.1-dev | Modelo de difusion texto-a-imagen base | No disponible en la informacion | No aplica | Licencia FLUX.1-dev (no comercial en su configuracion por defecto) | Hugging Face |
| Otros LoRA de DreamBooth sobre FLUX.1-dev | Adaptadores de estilo o sujeto | Variable (rank 8-64 tipico) | No aplica | Generalmente la del base | Hugging Face |

No se dispone de datos de benchmarks ni de otros adaptadores concretos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia "other": la model card remite expresamente a la licencia de `black-forest-labs/FLUX.1-dev`, que restringe el uso comercial de la version `dev`; hay que revisar ese texto antes de usar las imagenes generadas en un producto.
- La model card es la plantilla auto-generada y contiene secciones `TODO` sin completar en "How to use", "Limitations and bias" y "Training details", por lo que no hay documentacion de sesgos ni de problemas conocidos.
- No se documenta el dataset de entrenamiento: se desconoce si incluye material con derechos de autor o datos personales, y no se puede evaluar el riesgo de sobreajuste a las imagenes concretas usadas.
- El estilo esta muy acotado a iconos de pixel art de 16 bits sobre fondo blanco; fuera de ese dominio el adaptador puede degradar la calidad o introducir el estilo de forma no deseada.
- La activacion depende del token `PXCON`; no se ha documentado su fuerza, ni el peso recomendado del LoRA, ni el comportamiento al combinarlo con otros adaptadores.
- No hay datos de sesgos, de alucinacion visual ni de rendimiento cuantitativo publicados.
- No existe soporte ni mantenimiento documentado del autor, y el repositorio tiene 0 descargas, por lo que no hay evidencia externa de que los pesos funcionen fuera del entorno del widget.
- Riesgo de inestabilidad de entrenamiento: el learning rate 0,0002 con 1500 pasos y batch 12 sugiere una receta concreta que no se ha validado; sin abliteraturas, lo prudente es probar primero el peso del adaptador y comparar con el base.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/graceyun/dsv6_lr_0.0002_steps_1500_rank_16_bs_12
- Modelo base FLUX.1-dev: https://huggingface.co/black-forest-labs/FLUX.1-dev
- Licencia de FLUX.1-dev: https://huggingface.co/black-forest-labs/FLUX.1-dev/blob/main/LICENSE.md
- Documentacion de DreamBooth con Flux en diffusers: https://github.com/huggingface/diffusers/blob/main/examples/dreambooth/README_flux.md
- Carga de adaptadores LoRA en diffusers: https://huggingface.co/docs/diffusers/main/en/using-diffusers/loading_adapters
- Paper de DreamBooth: https://dreambooth.github.io/
- Repositorio de diffusers: https://github.com/huggingface/diffusers
