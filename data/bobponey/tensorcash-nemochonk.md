# bobponey/tensorcash-nemochonk

## Resumen

`bobponey/tensorcash-nemochonk` es un espejo de pesos en formato GGUF del modelo de texto `mistralai/NemoChonk-Nano-95B-A7B-Preview`, publicado por el usuario bobponey para su uso por el minero de TensorCash. No es un modelo entrenado ni ajustado por el autor del repositorio: es una conversion del checkpoint oficial de Mistral AI a GGUF mediante `convert_hf_to_gguf.py` de llama.cpp (commit `055a5ff`), con tensores en BF16 y los expertos enrutados mantenidos en MXFP4, la cuantizacion en la que Mistral los distribuye.

El archivo resultante, `nemochonk-text-bf16-mxfp4.gguf`, ocupa 58,0 GB y se reparte en 109 fragmentos de 512 MiB (el ultimo mas pequeno) bajo el directorio `o/`, cada uno nombrado por su SHA-256, con un manifiesto que permite reconstruirlo y verificarlo. La relevancia de este repositorio es operativa: sirve para reproducir bit a bit el fichero que carga el minero TensorCash, no para aportar mejoras de calidad respecto al modelo base.

Al tratarse de un modelo de la familia NemoChonk de Mistral bajo licencia `mistral-5-ecosystem-open-weight`, su uso esta sujeto a los terminos de Mistral y no a una licencia abierta estandar. La informacion publicada no detalla arquitectura interna, datos de entrenamiento ni evaluaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de tipo MoE segun la nomenclatura A7B del checkpoint) |
| Parametros totales | no disponible (la denominacion del checkpoint indica 95B) |
| Parametros activos | no disponible (la denominacion del checkpoint indica 7B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 en los tensores generales; MXFP4 en los expertos enrutados |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight (etiqueta `other`) |
| Formato de pesos | GGUF (fichero `nemochonk-text-bf16-mxfp4.gguf`, 58,0 GB) |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura interna, el numero de tokens de entrenamiento, la composicion del dataset ni las tecnicas de alineacion (RLHF, DPO u otras) en la informacion disponible. La nomenclatura del checkpoint base, `NemoChonk-Nano-95B-A7B-Preview`, sugiere un modelo de mezcla de expertos con aproximadamente 95.000 millones de parametros totales y unos 7.000 millones activos por token, pero no hay confirmacion tecnica en la model card.

La unica informacion tecnica concreta es el proceso de conversion: el checkpoint de Mistral en la revision `8b1fcd46eae2d962c3ccdab0d1dc929990ac2a07` se convirtio con `convert_hf_to_gguf.py` de llama.cpp en el commit `055a5ff`, usando las opciones `--mistral-format --outtype bf16 --no-mtp`. El resultado conserva los tensores en BF16 y deja los expertos enrutados en MXFP4, el formato original de Mistral. La conversion es determinista: repetirla desde una carpeta llamada `NemoChonk-Nano-95B-A7B-Preview` produce exactamente los mismos bytes. La inferencia requiere una version de llama.cpp con soporte para NemoChonk, es decir, el commit `055a5ff` o posterior.

## Capacidades

- Generacion de texto en el modelo base; las capacidades concretas no estan documentadas en la informacion disponible.
- No se documenta soporte de tool calling ni de function calling.
- No se documenta soporte de agentes ni de razonamiento multi-paso.
- Capacidades multilingues: no disponibles.
- No se documenta modo de razonamiento, vision ni audio. El fichero es explicitamente el modelo de texto (`--no-mtp`), no un componente multimodal.
- El repositorio no incluye tokenizador, plantilla de chat ni configuracion de inferencia; deben obtenerse del checkpoint base de Mistral.

## Casos de uso

- Reproduccion y verificacion de integridad de pesos: reconstruir `nemochonk-text-bf16-mxfp4.gguf` a partir de los 109 fragmentos y comprobar que el SHA-256 coincide con `111d85229ccf7e8aa663dee07d02e72a5ae4c297c2787fba3dbd5ea473380e54`. Es el caso de uso principal del repositorio.
- Ejecucion del minero TensorCash: el repositorio existe precisamente para servir el fichero que carga el minero; quien opere ese software puede descargar los fragmentos de forma reanudable con `fetch.py`.
- Inferencia local con llama.cpp: cargar el GGUF en una compilacion reciente de llama.cpp (commit `055a5ff` o posterior) para ejecutar el modelo de texto en local sin depender del formato original de Mistral.
- Auditoria de cadena de suministro: comparar los bytes reconstruidos con una conversion propia del checkpoint base para validar que el espejo no ha sido manipulado.
- Archivado a largo plazo: el almacenamiento por chunks nombrados por hash y el manifiesto ordenado facilitan la conservacion verificable de los pesos.
- Integracion en pipelines de descarga distribuida: el esquema de 109 fragmentos de 512 MiB con reanudacion permite paralelizar y reanudar descargas en entornos con conectividad limitada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero GGUF pesa 58,0 GB, por lo que se necesita al menos esa cantidad de memoria (VRAM o RAM combinada) para cargarlo completo; no se dispone de estimaciones de overhead adicional.
- GPU recomendadas: no disponible en la informacion proporcionada. Por volumen de pesos, encajan aceleradores con 64 GB o mas de memoria (por ejemplo, A100 80 GB o H100), aunque no hay datos publicados que lo confirmen.
- GPU de consumo: no cabe en GPUs consumer de 24 GB o menos sin tecnicas de offload a RAM del sistema; no se documenta ningun esquema de offload.
- Opciones de despliegue: llama.cpp con soporte NemoChonk (commit `055a5ff` o posterior). No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones detalladas del modelo base en la informacion proporcionada, por lo que no es posible establecer una comparativa cuantitativa fiable con alternativas.

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| bobponey/tensorcash-nemochonk | no disponible (95B/A7B segun nombre) | no disponible | mistral-5-ecosystem-open-weight | GGUF (BF16 + MXFP4) | Espejo de pesos para TensorCash |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | no disponible (95B/A7B segun nombre) | no disponible | mistral-5-ecosystem-open-weight | safetensors (repositorio original) | Modelo base del que deriva este espejo |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | No hay informacion suficiente para comparar |

## Limitaciones y advertencias

- Este repositorio no es un modelo entrenado ni ajustado: es una conversion de pesos del checkpoint de Mistral. Cualquier limitacion del modelo base (sesgos, alucinacion, idiomas) se hereda sin cambios.
- No hay informacion sobre sesgos conocidos ni sobre tasas de alucinacion.
- No se documentan idiomas soportados ni longitud de contexto, por lo que no se puede evaluar su idoneidad multilingue ni para contextos largos.
- Licencia `mistral-5-ecosystem-open-weight`: no es una licencia abierta estandar; el uso comercial y la redistribucion estan sujetos a los terminos de Mistral recogidos en `LICENSE.md`. Es obligatorio revisarlos antes de cualquier despliegue en produccion.
- La inferencia exige una version concreta o posterior de llama.cpp (commit `055a5ff`); versiones anteriores no cargaran el modelo.
- El repositorio carece de tokenizador, plantilla de chat y configuracion; usarlo requiere obtener esos artefactos del checkpoint base.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, y no cuenta con validacion de la comunidad; conviene verificar el SHA-256 tras la reconstruccion.
- El contenido de `THIRD_PARTY_NOTICES` incluye la atribucion y el aviso de modificacion; debe conservarse en cualquier redistribucion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/bobponey/tensorcash-nemochonk
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Licencia del modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview/blob/main/LICENSE.md
- llama.cpp (herramienta de conversion y runtime): https://github.com/ggml-org/llama.cpp
- Script de descarga y verificacion incluido en el repositorio: `fetch.py` (dentro del propio repositorio)
