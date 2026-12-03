# Alex240z/H3_Noise_Fix_v2

## Resumen

H3_Noise_Fix_v2 es un adaptador LoRA de autodestilación (QLoRA) desarrollado por Alex240z para el modelo de difusión texto-a-imagen MiniMax-H3-Image. Resuelve un defecto concreto del modelo base: en modo texto-a-imagen puro, MiniMax-H3-Image genera ruido de alta frecuencia excesivo que se traduce en imágenes con grano, texturas "costrosas" y manchas antinaturales en la piel. El autor detectó que pasar una imagen vacía como condicionamiento de visión suavizaba ese ruido, pero a costa de sobrecarga de condicionamiento y posibles cambios de composición.

La LoRA destila las predicciones de velocidad de los pasos tardíos (pasos 2 a 5) del modelo en modo T2I puro hacia las de su propio "profesor" condicionado con imagen vacía, mientras ancla los pasos iniciales de composición (pasos 0 y 1) al comportamiento original. De este modo se conserva la adherencia al prompt, la pose y el encuadre, eliminando el grano sin necesidad del truco de la imagen vacía.

El adaptador tiene 216,1 MB en bfloat16, cubre los 50 bloques del transformer y se distribuye con licencia Apache 2.0. Está pensado exclusivamente para checkpoints podados de MiniMax-H3-Image en ComfyUI, y su relevancia radica en que mejora la calidad de salida de un modelo de difusión sin reentrenar ni sustituir los pesos base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre transformer de difusion MiniMax-H3-Image |
| Parametros totales | no disponible (adaptador de 216,1 MB en bfloat16) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Compatible con checkpoints base `int8_convrot`, `fp8` y `bf16`; pesos del adaptador en bfloat16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (LoRA estandar de ComfyUI, 250 pares de modulos en 50 bloques) |

## Arquitectura y entrenamiento

El adaptador es una QLoRA de autodestilación aplicada sobre un checkpoint podado de MiniMax-H3-Image en `int8_convrot`. Se entrenaron 250 pares de modulos repartidos por los 50 bloques del transformer: `attn.qkv_proj`, `attn.out_proj`, `mlp.fc1` y `mlp.fc2` con rango 16 y alpha 16, y `adaln_proj.linear` con rango 8 y alpha 8. El objetivo de destilación empuja las predicciones de velocidad T2I puras de los pasos 2 a 5 hacia las predicciones del profesor condicionado con imagen vacía, mientras que los pasos 0 y 1 se anclan al T2I original con `anchor_prob = 0.5` y `anchor_weight = 0.75`.

El entrenamiento consistió en 300 pasos de optimizador con acumulación de gradiente 2 (600 prompts sin repetición), mezcla multirresolución de 2048×2048 (dos tercios) y 4096×4096 (un tercio), optimizador AdamW con LR pico de 1e-4 y decaimiento coseno hasta 1e-5. Los datos provienen de un mazo curado de 1.500 prompts del que se muestrearon 600, con mezcla equilibrada de estilos: `open-image-preferences-v1-binarized` (12 categorías de estilo), `anime-caption-danbooru-2021-sfw-5m-hq`, Google DOCCI, Google PartiPrompts y prompts editoriales de retrato y superficie artística. Todo el entrenamiento se ejecutó en una única NVIDIA RTX 5090 de 32 GB.

## Capacidades

- Eliminación de ruido de alta frecuencia y grano en generaciones texto-a-imagen puras sobre MiniMax-H3-Image.
- Mejora de la nitidez de detalle en pasos tardíos de muestreo sin alterar la composición de los pasos iniciales.
- Preservación de adherencia al prompt, pose y encuadre gracias al anclaje de los pasos 0 y 1.
- Aplicación programable por pasos mediante ComfyUI-DualScheduledLoRA, con horarios de dos etapas.
- Compatibilidad con flujos de visión o referencia mediante `skip_with_vision`, que desactiva la LoRA cuando ya hay tokens de imagen.
- Funcionamiento sobre modelos cuantizados `int8_convrot` donde el hook LoRA nativo de ComfyUI falla en `inplace_update`.
- No aporta capacidades de texto, razonamiento, código ni tool calling: es un adaptador puramente generativo de imagen.

## Casos de uso

- Producción de retratos fotorrealistas: la LoRA reduce el grano y las manchas en piel que el modelo base genera en T2I puro, lo que la hace adecuada para encargos de retrato editorial donde la textura de piel es crítica.
- Ilustración y anime: con el mazo de entrenamiento equilibrado en estilos, mejora la limpieza de líneas y superficies en generaciones de ilustración y anime sin necesidad de imagen de referencia.
- Renderizado 3D y arte digital: elimina el ruido de alta frecuencia en superficies lisas y materiales sintéticos, donde el grano del modelo base resulta más visible.
- Flujos de trabajo en ComfyUI con horario por pasos: integrada con ComfyUI-DualScheduledLoRA, permite aplicar la LoRA solo en los pasos 2 a 5 y mantener la composición original en los pasos 0 y 1, ideal para pipelines que priorizan fidelidad al prompt.
- Generación a alta resolución: entrenada con mezcla de 2048×2048 y 4096×4096, es adecuada para producciones que requieren detalle fino a resoluciones altas.
- Sustitución del truco de imagen vacía: en pipelines que hoy pasan una imagen vacía para limpiar el ruido, la LoRA elimina esa sobrecarga de condicionamiento y el riesgo de desplazamiento de composición.
- Ajuste fino de estética en estudios pequeños: al ser un adaptador ligero de 216 MB sobre un modelo podado, permite iterar estilos en hardware de consumo como una RTX 5090.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El autor reporta metricas internas de entrenamiento:

| Metrica | Valor |
|---|---|
| Reduccion de error de alta frecuencia frente al profesor (EMA, paso 300) | +59,3 % |
| Reduccion en paso 4 | +65 % a +80 % |
| Reduccion en paso 5 | +59 % a +70 % |
| Reduccion en v1 (referencia) | +33 % a +38 % |
| Deriva del ancla en pasos iniciales | 0,002 a 0,03 |

## Requisitos de hardware

- VRAM estimada para inferencia: depende del checkpoint base de MiniMax-H3-Image; el adaptador en si ocupa 216,1 MB en bfloat16 y se suma a la memoria del modelo base.
- GPU recomendadas: el autor entreno en una NVIDIA RTX 5090 (32 GB); para inferencia se requiere una GPU capaz de alojar el checkpoint base podado en `int8_convrot`, `fp8` o `bf16`.
- Cabe en GPU de consumo: si, segun el autor, en una RTX 5090 de 32 GB con el checkpoint podado.
- Opciones de despliegue: ComfyUI con el nodo estandar `Load LoRA` o con ComfyUI-DualScheduledLoRA para horarios por pasos.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. No se han proporcionado datos de adaptadores LoRA comparables para MiniMax-H3-Image ni de modelos de difusion alternativos con los que contrastar parametros, contexto, rendimiento, licencia y disponibilidad.

## Limitaciones y advertencias

- Diseñada especificamente para denoising T2I puro sobre MiniMax-H3-Image podado; es innecesaria cuando ya se proporciona una imagen de entrada o referencia.
- No compatible con checkpoints sin podar de video o imagen cuyas capas `adaln_proj` tienen dimension de entrada 2688; solo funciona con anchura de entrada 8.
- Puede requerir fuerzas superiores a 1,00 para ser efectiva en el estado actual, segun el autor.
- El uso comercial queda sujeto a la licencia del modelo base MiniMax-H3 upstream, ademas de la Apache 2.0 del adaptador.
- Riesgo de sesgos y alucinaciones visuales heredado del modelo base, no evaluado en la informacion disponible.
- No se han publicado evaluaciones independientes de calidad de imagen ni comparaciones objetivas con el modelo base sin la LoRA.
- El repositorio registra 0 descargas en el momento de la consulta, por lo que no hay evidencia de validacion por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Alex240z/H3_Noise_Fix_v2
- Modelo base: https://huggingface.co/MiniMaxAI/MiniMax-H3-Image
- Repositorio ComfyUI-DualScheduledLoRA: https://github.com/Alex240z/ComfyUI-DualScheduledLoRA
