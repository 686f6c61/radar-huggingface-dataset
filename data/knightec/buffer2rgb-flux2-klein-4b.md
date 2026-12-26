# KnighTec/Buffer2RGB-FLUX2-Klein-4B

## Resumen

Buffer2RGB-FLUX2-Klein-4B es un adaptador LoRA de rango 128 desarrollado por KnighTec que convierte el modelo base FLUX.2 Klein Base 4B de Black Forest Labs en un renderizador neuronal directo (*forward renderer*) para imagenes de videojuegos. El flujo completo forma parte de un prototipo de investigacion denominado FLUX.2 Neural Rendering v0.1, que aplica *inverse rendering* (prediccion de albedo, normales de superficie e irradiancia con los predictores de Marigold V2 y un modelo de irradiancia propio) y despues re-renderiza la escena mediante el LoRA condicionado por esos tres mapas y un texto descriptivo.

El objetivo es el sim-to-real en capturas de videojuegos: transformar imagenes sinteticas de motor grafico en fotografias realistas conservando la geometria y los materiales subyacentes. El entrenamiento se realizo con 10.000 fotografias del dataset pexels-10k-manifest y 882 capturas de juegos del dataset game-screenshots, y se publican los pesos EMA del paso 10.000 junto con el codigo de inferencia. Es relevante porque ofrece un pipeline reproducible de renderizado neuronal offline sobre un modelo de difusion de 4.000 millones de parametros con licencia Apache 2.0, aunque se trata de un prototipo experimental sin garantias de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rango 128) sobre modelo de difusion FLUX.2 Klein Base 4B; pipeline image-to-image |
| Parametros totales | No disponible (adaptador sobre un modelo base de 4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (inferencia documentada en BF16 para el modelo base y FP16 para los mapas) |
| Idiomas soportados | No disponible (el condicionamiento textual es en ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | Pesos de LoRA compatibles con diffusers (formato exacto no disponible); tamano del repo 0,8 GB |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 128 acoplado al modelo de difusion FLUX.2 Klein Base 4B de Black Forest Labs. El pipeline de inferencia tiene dos etapas: primero un *inverse renderer* basado en los predictores originales de Marigold V2 para albedo y normales de superficie, junto con el modelo de irradiancia marigold-v2-irradiance de KnighTec; despues el modelo base con el LoRA realiza el *forward rendering* a partir de esos tres mapas y una leyenda (caption). Las entradas son tres PNG RGB de 8 bits alineados de 1920x1072: albedo en sRGB, normales con XYZ en espacio de camara codificados de [-1, 1] a RGB 0-255, e irradiancia en sRGB tras tone mapping.

El entrenamiento combino 10.000 fotografias (pexels-10k-manifest) y 882 capturas de videojuegos (game-screenshots). Se publican los pesos EMA del paso 10.000. La inferencia por defecto emplea CFG 24, 50 pasos Euler, shift 4,63 y semilla 42, con una descripcion fotografica como prompt positivo y una descripcion de render por ordenador como prompt negativo. No se documenta en la informacion disponible el uso de RLHF, DPO ni tecnicas de decodificacion especulativa.

## Capacidades

- Renderizado neuronal directo (*forward rendering*) de imagenes: genera una re-renderizacion fotorrealista a partir de albedo, normales e irradiancia mas una leyenda.
- Re-renderizado de capturas de videojuegos (*sim-to-real*): recibe una captura, ejecuta el inverse renderer y produce la version fotorrealista.
- Inverse rendering mediante componentes externos (Marigold V2 para albedo y normales, marigold-v2-irradiance para irradiancia), no integrados en los pesos del LoRA.
- Condicionamiento textual mediante prompt positivo y negativo, con control de fuerza de guiado (CFG).
- Generacion de leyendas automatica para la captura de entrada, con opcion de saltarla pasando un prompt manual.
- Ejecucion offline sobre imagenes individuales, con guardado de resultado, recorte de entrada, tres mapas y archivo de ajustes en cada ejecucion.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision conversacional, audio ni *thinking mode*.

## Casos de uso

- Re-renderizado de capturas para material de marketing: a partir de una captura de juego con el HUD oculto, el pipeline produce una imagen fotorrealista que conserva composicion y materiales, util para teasers y prensa sin rehacer la escena en el motor.
- Prototipado de direccion artistica: comparar rapidamente como se veria una escena sintetica bajo iluminacion y materiales fotograficos ajustando CFG y la leyenda, antes de invertir tiempo en shaders o assets definitivos.
- Investigacion en sim-to-real: usar los tres mapas G-buffer (albedo, normales, irradiancia) exportados por el script como banco de pruebas para evaluar tecnicas de renderizado neuronal frente a un render de referencia.
- Renderizado condicionado con buffers propios: si un motor grafico ya exporta albedo, normales e irradiancia alineados a 1920x1072, se puede invocar el modo `--buffers-only` para obtener la version fotografica sin pasar por el inverse renderer.
- Generacion de datos sinteticos fotorrealistas: producir pares captura sintetica / re-render fotografico para entrenar otros modelos de vision o de renderizado con pares alineados.
- Demostraciones y evaluacion cualitativa de LoRA sobre modelos de difusion: el repositorio incluye codigo de inferencia y ejemplos comparativos (original a la izquierda, re-render a la derecha) que sirven para ilustrar el efecto de un adaptador de rango 128 sobre FLUX.2 Klein 4B.
- Estudio de control por CFG en renderizado: el autor documenta que bajar a CFG 10 reduce cambios no deseados en caras y texturas, y que CFG 1 desactiva el guiado, lo que permite analizar el compromiso fidelidad/realismo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Inferencia documentada en una NVIDIA H200 con soporte BF16 y driver compatible con CUDA 13; el autor indica que se probo en una sola H200.
- La primera ejecucion descarga aproximadamente 80 GB de pesos (modelo base FLUX.2 Klein 4B, predictores Marigold V2, modelo de irradiancia y dependencias), por lo que se necesita espacio en disco equivalente.
- No se proporcionan estimaciones de VRAM por cuantizacion; el pipeline usa BF16 en el modelo base y FP16 en los mapas internos.
- No hay datos sobre si cabe en GPU de consumo (por ejemplo RTX 4090) ni sobre cuantizaciones GGUF o NF4.
- El adaptador en si ocupa 0,8 GB en el repositorio de Hugging Face.
- Opciones de despliegue: script propio de inferencia sobre diffusers con entorno gestionado por `uv`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- No se publican cifras de latencia ni throughput; el script ejecuta 50 pasos Euler a CFG 24 por imagen.
- La resolucion de trabajo es fija en 1920x1072 mediante recorte central; entradas mas pequenas requieren `--allow-upscale`.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto / resolucion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Buffer2RGB-FLUX2-Klein-4B | LoRA de renderizado neuronal sobre FLUX.2 Klein 4B | Adaptador rango 128 sobre base de 4B | 1920x1072 (recorte central) | Apache 2.0 | Hugging Face (KnighTec) |
| FLUX.2 Klein Base 4B (base) | Modelo de difusion texto/imagen | 4B | No disponible | No disponible en la informacion proporcionada | Hugging Face (Black Forest Labs) |
| Marigold V2 | Predictores de profundidad, normales y albedo por difusion | No disponible | No disponible | No disponible en la informacion proporcionada | GitHub huawei-bayerlab/marigold-v2 |
| marigold-v2-irradiance (KnighTec) | Modelo de irradiancia para inverse rendering | No disponible | No disponible | No disponible en la informacion proporcionada | Hugging Face (KnighTec) |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Se trata de un prototipo de investigacion experimental (v0.1, pesos EMA del paso 10.000), no de un modelo listo para produccion.
- El campo `inference: false` aparece en los metadatos de la model card, aunque se incluye codigo de inferencia propio; no hay integracion estandar con pipelines de diffusers.
- Requiere Linux, Git, `uv`, GPU NVIDIA con BF16 y driver compatible con CUDA 13; no se documenta soporte para otros entornos.
- La resolucion esta fijada a 1920x1072 por recorte central; las capturas con HUD dan peores resultados y las entradas menores exigen `--allow-upscale`.
- Con CFG alto (24 por defecto) pueden aparecer cambios excesivos en rostros y texturas; el autor recomienda bajar a CFG 10 o desactivar el guiado con CFG 1.
- Reutilizar los PNG de 8 bits exportados por el flujo de captura puede alterar el resultado respecto al flujo interno en FP16.
- El inverse renderer depende de modelos externos (Marigold V2 y marigold-v2-irradiance), por lo que los errores de prediccion de albedo, normales o irradiancia se propagan al render final.
- El condicionamiento textual esta documentado solo en ingles; no hay informacion sobre soporte multilingue.
- Riesgo de alucinacion visual: al ser un modelo generativo, puede introducir o modificar detalles de la escena no presentes en los buffers de entrada.
- La licencia del adaptador es Apache 2.0, pero el uso comercial esta sujeto tambien a la licencia y condiciones del modelo base FLUX.2 Klein Base 4B y de los modelos Marigold utilizados, que no se detallan en la informacion disponible.
- El volumen de descarga inicial (unos 80 GB) y la ausencia de cifras de VRAM o latencia complican la planificacion de despliegues en infraestructura propia.
- Los datos de entrenamiento son de dominio acotado (10.000 fotos de Pexels y 882 capturas de juegos), por lo que la generalizacion a otros estilos visuales no esta documentada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/KnighTec/Buffer2RGB-FLUX2-Klein-4B
- Modelo base: https://huggingface.co/black-forest-labs/FLUX.2-klein-base-4B
- Modelo de irradiancia: https://huggingface.co/KnighTec/marigold-v2-irradiance
- Repositorio Marigold V2: https://github.com/huawei-bayerlab/marigold-v2
- Dataset de fotografias: https://huggingface.co/datasets/KnighTec/pexels-10k-manifest
- Dataset de capturas de juegos: https://huggingface.co/datasets/KnighTec/game-screenshots
