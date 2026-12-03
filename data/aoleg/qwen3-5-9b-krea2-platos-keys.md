# aoleg/qwen3.5-9b-krea2-platos-keys

## Resumen

`aoleg/qwen3.5-9b-krea2-platos-keys` no es un modelo generativo en sentido estricto, sino un conjunto de dos archivos de "claves" (keys) que permiten al modelo de imagen Krea 2 leer sus prompts a traves del codificador de texto Qwen 3.5 9B en lugar de su codificador nativo Qwen3-VL 4B. Lo publica el desarrollador aoleg y se integra mediante la extension `sd-forge-platos-key` para Forge Neo. El objetivo es mejorar la calidad de la comprension del prompt (especialmente en texto renderizado dentro de la imagen) usando un codificador de mayor tamano.

La tecnica subyacente es "Plato's Key", un metodo de Stanford Hazy Research que aprende una transformacion lineal (mapas ridge por capa) mas un pequeno proyector entrenado, de forma que el condicionamiento que produce el codificador grande sea aproximadamente equivalente al que Krea 2 espera de su propio codificador. El primer archivo (416 MB) se ajusta sobre Qwen 3.5 9B estandar; el segundo (252 MB) se ajusta sobre el upsampler de prompts de FLUX 3, que es un fine-tune de Qwen 3.5 9B.

Es relevante porque demuestra una via practica para "intercambiar" codificadores de texto en pipelines de difusion sin reentrenar el modelo de imagen, algo de interes para quien quiera mejorar el seguimiento de prompts o el renderizado de letras en Krea 2. El repo pesa 1,9 GB y tiene 161 descargas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Claves lineales (mapas ridge por capa) + proyector entrenado sobre un codificador transformer (Qwen 3.5 9B) para adaptarlo al codificador Qwen3-VL 4B de Krea 2 |
| Parametros totales | No disponible (los archivos pesan 416 MB y 252 MB; el codificador base Qwen 3.5 9B tiene 9B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible para las claves; el codificador base se usa en variantes como `qwen3.5_9b_int8_convrot.safetensors` (int8) |
| Idiomas soportados | No disponible |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors (layout de ComfyUI-PlatoKeys, con tensores extra `probe` y `residual.*`) |

## Arquitectura y entrenamiento

Cada archivo contiene una clave lineal compuesta por doce mapas ridge, uno por cada capa que Krea 2 lee del codificador de texto, mas (en el primer archivo) un pequeno proyector entrenado encima. El metodo sigue el trabajo "Plato's Key" de Vivien Cheng, Jerry Liu, Morris Yau y Chris Re (Stanford Hazy Research), que aprende a traducir lo que dice un codificador de texto a lo que habria dicho otro.

El primer archivo se ajusto sobre Qwen 3.5 9B estandar (o su variante "heretic") y se usa con el codificador stock, por ejemplo la version int8 de Comfy-Org. El segundo se ajusto exclusivamente sobre el upsampler de prompts de FLUX 3, un fine-tune de Qwen 3.5 9B cuyos estados internos se han desplazado respecto al modelo base, por lo que requiere su propia clave. No se detalla el numero de tokens, la composicion del dataset ni si hubo RLHF o DPO; la informacion disponible no lo cubre.

Una innovacion practica es el mecanismo de seleccion automatica: cada clave incorpora la respuesta del codificador a una frase sonda fija (`probe`) y la extension compara el codificador seleccionado con esas respuestas en el primer prompt, eligiendo la clave adecuada e informando por consola.

## Capacidades

- Adaptacion de codificador de texto: permite a Krea 2 interpretar prompts leidos por Qwen 3.5 9B en lugar de su Qwen3-VL 4B nativo.
- Mejora del renderizado de texto en imagen: segun el autor, el codificador stock rinde mejor en lettering que el upsampler de FLUX 3.
- Soporte de dos variantes de codificador: una clave para Qwen 3.5 9B estandar y otra para el upsampler de FLUX 3.
- Seleccion automatica de clave mediante sonda interna.
- Integracion con Forge Neo a traves de `sd-forge-platos-key`.
- No es un modelo de generacion de texto, codigo, vision ni tool calling; su funcion es exclusivamente de condicionamiento.

## Casos de uso

- Generacion de imagenes con Krea 2 y prompts complejos: usar el codificador Qwen 3.5 9B para obtener un condicionamiento mas rico en descripciones largas, aprovechando el mayor tamano del codificador.
- Renderizado de texto dentro de la imagen: escenas con carteles, rotulos o tipografia (como el ejemplo de la model card con posters sovieticos) se benefician de la clave ajustada sobre el codificador stock, que el autor considera mejor en lettering.
- Flujos de trabajo en Forge Neo: instalar `sd-forge-platos-key`, colocar la clave junto al codificador y seleccionar Krea 2, su VAE y Qwen 3.5 9B para generar sin cambiar el pipeline habitual.
- Uso del upsampler de FLUX 3 como redactor de prompts: emplear la segunda clave cuando se quiera que el upsampler reescriba prompts detallados antes de pasarlos a Krea 2.
- Experimentacion e investigacion: estudiar la transferencia entre codificadores de texto en pipelines de difusion y reproducir el metodo Plato's Key sobre otros pares de codificadores.
- Comparativa de codificadores: mantener ambas claves en la misma carpeta y dejar que la extension seleccione la adecuada segun el codificador cargado, para evaluar diferencias de calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; depende del codificador Qwen 3.5 9B cargado (9B parametros), no de las claves, que son ligeras (416 MB y 252 MB).
- GPU recomendadas: no disponibles. El codificador de 9B requiere VRAM considerable; las claves en si no anaden carga relevante.
- Cabe en GPU de consumo: no confirmado en la informacion disponible; depende de la cuantizacion del codificador (existe una variante int8).
- Opciones de despliegue: Forge Neo con la extension `sd-forge-platos-key`; el layout sigue ComfyUI-PlatoKeys, aunque el autor advierte que otros loaders no reproducen el ajuste y pueden rechazar los tensores extra.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen3.5-9b-krea2-platos-keys (este) | Claves de adaptacion de codificador | No disponible (archivos de 416 MB y 252 MB) | No disponible | AGPL-3.0 | Hugging Face, 161 descargas |
| ComfyUI-PlatoKeys (Nynxz) | Implementacion del formato de claves | No aplica | No aplica | No disponible | GitHub |
| sd-forge-platos-key (aoleg) | Extension de Forge Neo | No aplica | No aplica | No disponible | GitHub |

No se dispone de otros conjuntos de claves comparables en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo autonomo: sin Krea 2, el codificador Qwen 3.5 9B y la extension `sd-forge-platos-key` no produce imagenes.
- Dependencia de loader: las claves se ajustaron sobre el prompt tal como lo lee la extension; otros loaders no las reproduciran y pueden rechazar los tensores extra (`probe`, `residual.*`), segun el propio autor, que indica que esto no se ha probado.
- Seleccion de clave ligada al codificador: usar la clave equivocada (stock frente a upsampler de FLUX 3) degradara el condicionamiento.
- El upsampler de FLUX 3 tiene lettering mas debil que el codificador stock, segun la model card.
- Licencia AGPL-3.0: impone obligaciones de copyleft para uso en red; revisar antes de uso comercial.
- Sin datos de benchmarks, sesgos, alucinacion o rendimiento multilingue en la informacion disponible.
- El modelo base declarado es Qwen 3.5 9B, pero la ficha no documenta el entrenamiento del codificador ni su composicion de datos.

## Enlaces

- Hugging Face: https://huggingface.co/aoleg/qwen3.5-9b-krea2-platos-keys
- Extension Forge Neo: https://github.com/aoleg/sd-forge-platos-key
- ComfyUI-PlatoKeys (Nynxz): https://github.com/Nynxz/ComfyUI-PlatoKeys
- Blog Plato's Key (Stanford Hazy Research): https://hazyresearch.stanford.edu/blog/2026-11-25-platos-key
- Codificador Qwen 3.5 9B (Comfy-Org): https://huggingface.co/Comfy-Org/Qwen3.5
- Modelo base declarado: https://huggingface.co/Qwen/Qwen3.5-9B
