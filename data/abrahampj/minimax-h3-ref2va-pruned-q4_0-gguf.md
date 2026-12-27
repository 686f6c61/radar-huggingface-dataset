# AbrahamPJ/minimax-h3-ref2va-pruned-q4_0-gguf

## Resumen

`AbrahamPJ/minimax-h3-ref2va-pruned-q4_0-gguf` es una cuantizacion Q4_0 en formato GGUF del denoiser Ref2VA de MiniMax H3, el modelo de generacion de video con audio de MiniMax. La variante Ref2VA (reference-to-video) genera un clip con sonido que mantiene el sujeto de una imagen de referencia en una escena nueva. El archivo publicado deriva de la version podada de Abiray (`Abiray/MiniMax-H3-Pruned-GGUF`, originalmente Q4_K_M) y ha sido recuantizado a Q4_0 para ejecutarse en los kernels del NPU Hexagon a traves de la aplicacion Nightmare Mobile para Android.

La relevancia de esta publicacion no esta en el modelo base, sino en el empaquetado: traduce un denoiser de video de gran tamano a un GGUF de 11,6 GB compatible con inferencia en dispositivo movil, corrigiendo ademas 57 tensores que ComfyUI-GGUF almacena aplanados (tablas AdaLN y proyecciones) mediante las claves `comfy.gguf.orig_shape`, algo necesario para stable-diffusion.cpp. El repositorio suma 5.104 descargas y no registra likes. Los metadatos del Hub indican 20.111.438.744 parametros de pesos completos.

Es un archivo modificado, no un lanzamiento oficial de MiniMax ni de Abiray, y su licencia impone restricciones territoriales severas que afectan directamente a usuarios de Espana: el acuerdo excluye la Union Europea, el Reino Unido, la Republica de Corea y Estados Unidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en detalle; denoiser de difusion para video con audio (Ref2VA) de MiniMax H3 |
| Parametros totales | 20.111.438.744 (metadatos de pesos completos del Hub) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (modelo de difusion, no de lenguaje) |
| Tipos de cuantizacion | Q4_0 (unico archivo publicado); tensores F32 y F16 sin cuantizar conservados |
| Idiomas soportados | No disponibles |
| Licencia | MiniMax H3 Community License Agreement (`minimax-h3-community`) |
| Formato de pesos | GGUF (`h3_ref2va_pruned_q4_0.gguf`, 11.564.180.576 bytes) |
| SHA-256 | `4bee24cc671e96d542631315269d579eaa3c3d152f363975a6745b625f7889f3` |
| Modelo base | MiniMaxAI/MiniMax-H3 (via Abiray/MiniMax-H3-Pruned-GGUF) |
| Libreria | minimax-h3 |
| Tamano del repositorio | 11,6 GB |
| Fecha de creacion | 2026-11-04 |
| Ultima actualizacion | 2026-12-26 |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna de MiniMax H3 ni sobre su proceso de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO) en la informacion proporcionada. Lo que si se documenta es que el componente empaquetado es el **denoiser Ref2VA**, es decir, el modulo de difusion que, condicionado por una imagen de referencia y un prompt estructurado, denoisa el video y el audio conjuntamente.

El proceso de modificacion del archivo esta descrito con precision: se parte del GGUF podado Q4_K_M de Abiray y se recuantiza a Q4_0 porque los kernels del NPU Hexagon solo ejecutan Q4_0. Los tensores que no eran K-quants (F32, F16) mantienen sus valores originales, y los 57 tensores que ComfyUI-GGUF guarda aplanados (tablas AdaLN, proyecciones) recuperan su forma real a partir de las claves `comfy.gguf.orig_shape`, requisito de stable-diffusion.cpp. El modelo podado reduce el contador de cabezas, no las dimensiones de los tensores.

El pipeline de inferencia documentado usa cuatro pasos Euler con el LoRA turbo de Comfy-Org (`minimax_h3_ref2v_turbo_4step_v0.1`), CFG 1, y los VAE de video y audio de H3. En la aplicacion, el codificador de texto es Qwen3-VL-4B con la proyeccion ClipProj de NicoLab28 en lugar del codificador de 32B de H3, y la torre de vision de Qwen3-VL-4B lee la imagen de referencia, nombrada `Picture 1` en el prompt estructurado de H3.

## Capacidades

- Generacion de video a partir de una imagen de referencia (reference-to-video), manteniendo el sujeto de la imagen en una escena nueva.
- Generacion conjunta de audio y video (la variante Ref2VA produce un clip con sonido).
- Condicionamiento por imagen de referencia leida mediante una torre de vision (Qwen3-VL-4B en el pipeline documentado).
- Seguimiento de prompts estructurados de H3, con referencias nombradas como `Picture 1`.
- Inferencia en dispositivo movil Android mediante el NPU Hexagon de Qualcomm (ruta Nightmare Mobile).
- Generacion con pocos pasos: cuatro pasos Euler con LoRA turbo y CFG 1.
- Compatibilidad con stable-diffusion.cpp y ComfyUI-GGUF.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni multilingues para este archivo.

## Casos de uso

- **Aplicacion movil de generacion de video en Android**: el GGUF Q4_0 esta pensado para la ruta NPU Hexagon de Nightmare Mobile; un usuario final puede generar un clip con audio desde una foto de referencia sin conexion a la nube, gracias a los 11,6 GB del archivo y a los kernels Q4_0.
- **Prototipado de pipelines Ref2V en ComfyUI**: al conservar las claves `comfy.gguf.orig_shape`, el archivo se carga en ComfyUI-GGUF junto con el LoRA turbo de cuatro pasos y los VAE de H3 para iterar rapidamente sobre prompts estructurados.
- **Inferencia ligera con stable-diffusion.cpp**: el repositorio repara explicitamente las formas de los tensores que esta libreria necesita, de modo que sirve como punto de partida para demostraciones en CPU/GPU de gama media.
- **Investigacion sobre cuantizacion de modelos de difusion**: el archivo documenta una recuantizacion Q4_K_M a Q4_0 con tensores F32/F16 preservados, util como referencia reproducible para estudiar el impacto de la cuantizacion en denoisers de video con audio.
- **Despliegue en entornos con memoria limitada**: con 11,6 GB de pesos, permite ejecutar el denoiser en equipos donde la version completa no cabe, a cambio de la perdida de precision del Q4_0.
- **Evaluacion de la variante podada frente a la completa**: permite comparar visualmente la calidad de la version podada de Abiray en tareas de preservacion de identidad del sujeto en una escena nueva.
- **Integracion en apps de terceros**: al ser un GGUF estandar con forma de tensores corregida, puede cargarse desde cualquier runtime compatible con GGUF para difusion, siempre que se respete la licencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- **VRAM/RAM estimada para inferencia**: el archivo de pesos ocupa 11.564.180.576 bytes (unos 11,6 GB). Hay que sumar los VAE de video y audio de H3, el codificador de texto Qwen3-VL-4B con la proyeccion ClipProj y el LoRA turbo de cuatro pasos; no se proporcionan cifras concretas de memoria total.
- **GPU/NPU recomendados**: NPU Hexagon de Qualcomm (ruta objetivo, kernels Q4_0 para Android). No se enumeran GPU de escritorio recomendadas en la informacion disponible.
- **Cabe en GPU de consumo**: no disponible como dato confirmado; el tamano de pesos (11,6 GB) excede la VRAM de tarjetas de 8 GB y encaja en tarjetas de 16 GB o mas solo si el resto del pipeline cabe en la memoria restante.
- **Opciones de despliegue**: Nightmare Mobile (Android, NPU Hexagon), stable-diffusion.cpp (formas de tensor corregidas para esta libreria) y ComfyUI-GGUF (claves `comfy.gguf.orig_shape`). No se documenta soporte de vLLM, Ollama ni TGI, que no aplican a un denoiser de difusion.
- **Latencia y throughput**: no disponibles. El pipeline usa cuatro pasos Euler con CFG 1, lo que reduce el coste frente a una configuracion de mas pasos, pero no se publican tiempos.

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AbrahamPJ/minimax-h3-ref2va-pruned-q4_0-gguf | 20.111.438.744 | GGUF | Q4_0 | MiniMax H3 Community (excluye UE, RU, Corea, EE. UU.) | Publico en HF, 5.104 descargas |
| Abiray/MiniMax-H3-Pruned-GGUF | No disponible | GGUF | Q4_K_M | MiniMax H3 Community | Publico en HF (fuente de esta recuantizacion) |
| MiniMaxAI/MiniMax-H3 | No disponible | No disponible | No disponible | MiniMax H3 Community | Publico en HF (modelo base, incluye codificador de texto de 32B) |

No se dispone de datos de rendimiento ni de modelos comparables de la misma categoria y tamano en la informacion proporcionada, por lo que la comparativa se limita a origen, formato, cuantizacion y licencia.

## Limitaciones y advertencias

- **Restriccion territorial de licencia**: el acuerdo de la comunidad de MiniMax H3 no cubre la Union Europea, el Reino Unido, la Republica de Corea ni Estados Unidos. Un usuario en Espana no deberia descargar ni usar este archivo segun el propio autor; las restricciones de la seccion V y del Anexo A aplican a cualquiera que lo descargue.
- **Archivo modificado, no oficial**: es una recuantizacion de terceros (Q4_K_M a Q4_0) con reescritura de formas de tensores; el autor declara explicitamente que no implica respaldo de MiniMax ni de Abiray.
- **Perdida de calidad por cuantizacion**: Q4_0 es una cuantizacion de 4 bits sin las mejoras de los K-quants; se espera degradacion en la fidelidad del video y el audio frente a Q4_K_M o a los pesos originales, aunque no se publican metricas.
- **Version podada**: el modelo de partida ya estaba podado (se reduce el contador de cabezas, no las dimensiones de los tensores), lo que afecta a la calidad respecto al H3 completo; no hay evaluaciones disponibles.
- **Riesgo de alucinacion visual y de audio**: no se documentan tasas de error; los modelos de difusion condicionados por prompt estructurado pueden no respetar el sujeto de la referencia o generar incoherencias temporales.
- **Dependencias de pipeline**: requiere el LoRA turbo de cuatro pasos de Comfy-Org, los VAE de H3 y, en la app, Qwen3-VL-4B con la proyeccion ClipProj; sin ellos no reproduce el comportamiento descrito.
- **Compatibilidad de runtime limitada**: Q4_0 esta elegido por los kernels del NPU Hexagon; en otros backends puede no ser el formato mas eficiente.
- **Sin datos de idiomas, contexto ni benchmarks**: no se puede evaluar el soporte multilingue del prompt ni comparar con alternativas.
- **Idoneidad para produccion no verificada**: no se publican latencias, memoria total ni pruebas en dispositivo; el repositorio tiene 0 likes y no consta versionado de los cambios.
- **Metadatos incompletos**: la pipeline del Hub no esta disponible y los idiomas no se declaran.

## Enlaces

- [AbrahamPJ/minimax-h3-ref2va-pruned-q4_0-gguf](https://huggingface.co/AbrahamPJ/minimax-h3-ref2va-pruned-q4_0-gguf)
- [MiniMaxAI/MiniMax-H3 (modelo base)](https://huggingface.co/MiniMaxAI/MiniMax-H3)
- [Abiray/MiniMax-H3-Pruned-GGUF (fuente de la recuantizacion)](https://huggingface.co/Abiray/MiniMax-H3-Pruned-GGUF)
- [Comfy-Org/MiniMax-H3 (LoRA turbo de cuatro pasos)](https://huggingface.co/Comfy-Org/MiniMax-H3)
- [NicoLab28/ClipProj-MiniMax-H3 (proyeccion del codificador de texto)](https://huggingface.co/NicoLab28/ClipProj-MiniMax-H3)
- [Nightmare Mobile (repositorio de la app Android)](https://github.com/AbrahamPaulJ/nightmare-mobile)
