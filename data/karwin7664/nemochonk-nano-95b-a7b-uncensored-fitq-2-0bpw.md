# karwin7664/NemoChonk-Nano-95B-A7B-Uncensored-FITQ-2.0bpw

## Resumen

NemoChonk-Nano-95B-A7B-Uncensored-FITQ-2.0bpw es un checkpoint cuantizado del modelo OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored, una variante «uncensored» del modelo base mistralai/NemoChonk-Nano-95B-A7B-Preview. Lo publica el usuario karwin7664 en Hugging Face y utiliza el formato FITQ 1.0 (Fewest-Instruction Trellis Quantization), un formato de cuantizacion determinista y agnostico al hardware que permite ejecutar el mismo archivo en GPUs CUDA (de sm_70 a sm_120) y en Apple Metal mediante CUDAXceed, sin reconversion por arquitectura.

El checkpoint empaqueta 95.000 millones de parametros totales con 7.000 millones activos (arquitectura MoE de Mistral, familia mistral5, con encoder de vision tipo Pixtral) en un unico archivo `model.fitq` de 27,09 GB (25,23 GiB), lo que supone una tasa media de 2,0 bits por peso en el tronco y cuantizacion int8 del encoder de vision. El modelo es multimodal image-text-to-text y soporta ingles, coreano, chino y japones.

Su relevancia practica es que comprime un modelo MoE de 95B a un tamano manejable en equipos de consumo de gama alta, con verificacion criptografica de integridad (SHA-256 del payload) y una receta de conversion reproducible publicada por el autor. La licencia heredada es la mistral-5-ecosystem-open-weight-license, con restricciones de uso comercial que deben revisarse antes de desplegarlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (familia mistral5, variante NemoChonk-Nano) con encoder de vision tipo Pixtral |
| Parametros totales | 95B (segun el nombre del modelo; el resto de detalles en params.json) |
| Parametros activos | 7B (A7B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FITQ 1.0 (trellis quantization), objetivo 2,0 bpw en el tronco; encoder de vision en int8 |
| Idiomas soportados | Ingles (en), coreano (ko), chino (zh), japones (ja) |
| Licencia | mistral-5-ecosystem-open-weight-license (licencia «other») |
| Formato de pesos | `.fitq` (FITQ 1.0, paquete unico `model.fitq`); no hay safetensors ni GGUF en el repo |

Datos adicionales del repositorio: `model.fitq` ocupa 27.089.029.126 bytes (25,23 GiB) con SHA-256 `1304abdf50a8ff00adb0b84328865cc0e7e4a8740dd558c89e2a8962008fb8d8`; contiene 44.577 tensores; se incluye el tokenizador Tekken v15 (`tekken.json`, 31,98 MiB), `config.json`, `params.json`, `fitq_stats.json` (5,58 MiB) y `LICENSE.md`. El repo completo ocupa 27,1 GB.

## Arquitectura y entrenamiento

La arquitectura subyacente es un modelo de mezcla de expertos (MoE) de la familia mistral5 con rama de vision tipo Pixtral, orientado a tareas image-text-to-text. El checkpoint es una cuantizacion del modelo OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored, que a su vez deriva de mistralai/NemoChonk-Nano-95B-A7B-Preview. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La innovacion destacable de este checkpoint es el formato FITQ 1.0: una cuantizacion trellis determinista y neutra en hardware. Segun la model card, el mismo archivo se ejecuta en runtimes CUDA sm_70, sm_80, sm_86, sm_89, sm_90, sm_100 y sm_120, y en Apple Metal, mediante CUDAXceed, sin reconversion. La receta exacta de conversion fue `fitq quantize --model OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored --bpw 2.0 --quality fast --effort keep256 --vision int8 --allow-lowbit`, ejecutada con `fitq v1.0.2`, y el resultado se verifico con `python -m fitq.verify` (estado PASS) y `vx inspect`.

## Capacidades

- Generacion de texto multimodal: interpreta imagenes junto con texto (`pipeline: image-text-to-text`) gracias al encoder de vision Pixtral cuantizado en int8.
- Razonamiento y generacion de texto en ingles, coreano, chino y japones.
- Variante «uncensored»: la model card no documenta filtros de rechazo adicionales sobre el modelo base, orientado a usos sin restricciones de contenido, aunque no detalla el metodo de «uncensoring».
- Soporte de tool calling y agentes: no confirmado en la informacion disponible.
- Modo de razonamiento tipo etiquetas think: no confirmado en la informacion disponible.
- Capacidades de codigo o matematicas: no documentadas en la informacion disponible.

## Casos de uso

- Analisis de documentos con imagenes: procesar capturas, facturas o graficos y extraer texto o datos estructurados, aprovechando la rama de vision Pixtral del modelo.
- Atencion al cliente multilingue en Asia oriental: conversaciones en coreano, chino, japones e ingles con un unico checkpoint MoE que solo activa 7B de parametros por token, reduciendo el coste computacional por peticion.
- Asistentes de accesibilidad: describir imagenes o leer contenido visual en aplicaciones locales sobre Mac (Metal) o GPUs de consumo, al ser un unico archivo portable de 25 GiB.
- Investigacion sobre modelos sin filtros: estudiar el comportamiento de modelos «uncensored» y sus efectos en sesgos y alineacion, con verificacion criptografica del peso para reproducibilidad.
- Prototipado en entornos con un solo archivo: servir el modelo con `vx serve ./model.fitq` para pruebas de concepto sin pipelines de conversion adicionales.
- Despliegue en flotas heterogeneas de GPU: al ser hardware-portable en sm_70 a sm_120 y Metal, el mismo artefacto puede distribuirse a estaciones con distintas generaciones de GPU sin reconvertir.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: al menos ~27 GB para cargar el archivo completo en memoria; el peso de `model.fitq` es de 25,23 GiB. El modelo MoE con 7B activos reduce la computacion por token, pero la memoria debe alojar los 95B cuantizados a 2,0 bpw.
- GPUs recomendadas por compatibilidad declarada: cualquier CUDA con compute capability sm_70 (V100), sm_80 (A100), sm_86 (RTX 30), sm_89 (RTX 40), sm_90 (H100), sm_100 o sm_120.
- En GPU de consumo: encaja en RTX 3090/4090 con 24 GB solo si el runtime permite descargar parcialmente el peso a RAM; no cabe integro en 24 GB. Es apta una GPU con 32 GB (p. ej. RTX 5090) o caer a RAM del sistema con offload.
- Apple Metal: soportado via CUDAXceed; se necesitaria un Mac con memoria unificada superior a 27 GB (p. ej. 32 GB o 64 GB).
- Opciones de despliegue: runtime `fitq`/`vx` (`vx inspect`, `vx serve`); vLLM, llama.cpp, Ollama o TGI no aparecen como soportados en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Uncensored-FITQ-2.0bpw | 95B totales / 7B activos | no disponible | FITQ, 2,0 bpw | mistral-5-ecosystem-open-weight-license | 27,09 GB, int8 en vision |
| OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored | 95B / 7B | no disponible | pesoo sin cuantizar | no disponible | Modelo base directo |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95B / 7B | no disponible | no disponible | no disponible | Modelo original de Mistral |
| Modelos GGUF de 70B densos (referencia) | ~70B densos | 8K-128K | GGUF | variada | Mayor computo por token al no ser MoE |

No s disponen de cifras de rendimiento comparadas en la informacion disponible.

## Limitaciones y advertencias

- Riesgo de contenido no filtrado: la variante «uncensored» puede producir contenido que los modelos alineados rechazan; se necesita moderacion externa en produccion.
- Alucinaciones: la cuantizacion agresiva a 2,0 bpw con `--quality fast` puede degradar precision frente al modelo base sin cuantizar; no se han publicado evaluaciones de calidad de la cuantizacion.
- Cobertura idiomatica limitada: solo ingles, coreano, chino y japones; el castellano no figura entre los idiomas declarados.
- Longitud de contexto desconocida: no disponible en la informacion proporcionada.
- Restricciones de licencia: hereda mistral-5-ecosystem-open-weight-license, cuyos terminos no aparecen detallados en la ficha; hay que revisar `LICENSE.md` antes de usar comercialmente.
- Dependencia de un runtime propio: requiere el ecosistema `fitq`/`vx` (no GGUF), por lo que no es directamente desplegable en herramientas estandar como llama.cpp u Ollama.
- Modelo con 0 descargas y 0 likes y actualizado el mismo dia de su publicacion; sin evidencia publica de validacion independiente.
- La cuantizacion de vision en int8 puede afectar tareas finas (OCR de texto pequeno, detalles en imagenes).

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/karwin7664/NemoChonk-Nano-95B-A7B-Uncensored-FITQ-2.0bpw
- Modelo base directo: https://huggingface.co/OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored
- Modelo original de Mistral: mistralai/NemoChonk-Nano-95B-A7B-Preview (sin URL exacta en la informacion proporcionada)
