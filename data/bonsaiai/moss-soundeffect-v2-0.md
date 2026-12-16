# bonsaiai/MOSS-SoundEffect-v2.0

## Resumen

MOSS-SoundEffect-v2.0 es un modelo de generacion de efectos de sonido a partir de texto (text-to-audio) desarrollado originalmente por OpenMOSS-Team. Genera hasta 30 segundos de audio mono a 48 kHz a partir de una descripcion textual, combinando un DiT (diffusion transformer) de 1.3B parametros, un codificador de texto Qwen3-1.7B en fp16 y un VAE DAC. La version aqui descrita es una conversion cuantizada realizada por bonsaiai para ejecutarse en unidades de procesamiento neuronal (NPU) de distintos fabricantes.

El modelo original se distribuye bajo licencia Apache-2.0. Esta conversion mantiene la misma licencia y anade soporte especifico para AMD Ryzen AI NPU (XDNA2), Apple Neural Engine (Core AI), Qualcomm Hexagon NPU (QNN v73 y v81) y ggml sobre Hexagon. Es relevante porque permite ejecutar generacion de audio por difusion en hardware de consumo con NPU integrada, sin GPU dedicada, reduciendo el peso de descarga a entre 5 y 6.9 GB segun la plataforma.

Los pesos completos del modelo suman aproximadamente 2.800 millones de parametros, con un repositorio de 27.3 GB que incluye multiples exportaciones por plataforma. La inferencia no se realiza con transformers, llama.cpp ni ONNX, sino exclusivamente con la libreria bonsaiai.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (diffusion transformer) de 1.3B + codificador de texto Qwen3-1.7B (fp16) + VAE DAC |
| Parametros totales | 2.802.747.520 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrada textual; salida de hasta 30 s de audio) |
| Tipos de cuantizacion | Exportaciones cuantizadas por plataforma: IRON (AMD XDNA2), Core AI (Apple), QNN (Qualcomm), ggml (Hexagon); LUT8 en el DiT para Core AI |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, GGUF, paquetes nativos por NPU (IRON, Core AI, QNN) |

## Arquitectura y entrenamiento

El modelo sigue un esquema de difusion para generacion de audio: un DiT de 1.3B parametros actua como red generativa, condicionada por embeddings de texto producidos por un codificador Qwen3-1.7B en fp16, y un VAE DAC convierte las representaciones latentes en audio mono a 48 kHz. La salida puede alcanzar hasta 30 segundos de duracion.

La version de bonsaiai no reentrena el modelo: convierte los pesos originales de OpenMOSS-Team (commit `e35df4d82fbe87fcd5d14e5d100e349c0c3c076d`) a formatos ejecutables en NPU. Para Apple Core AI, el DiT se exporta con cuantizacion LUT8 (1.43 GB) y el codificador de texto en fp16 (2.82 GB); para AMD XDNA2 se usa IRON (6.83 GB); para Qualcomm se generan contextos precompilados QNN v73 (6.87 GB) y v81 (6.91 GB), ademas de una variante ggml para Hexagon (2.98 GB). No se dispone de informacion sobre el dataset de entrenamiento, numero de tokens, ni si hubo RLHF o DPO.

## Capacidades

- Generacion de efectos de sonido a partir de descripciones textuales, hasta 30 segundos por muestra.
- Audio de salida mono a 48 kHz.
- Condicionamiento por texto mediante codificador Qwen3-1.7B.
- Ejecucion en NPU sin GPU dedicada: AMD Ryzen AI (XDNA2), Apple Neural Engine, Qualcomm Hexagon (QNN y ggml).
- Descarga selectiva por plataforma: bonsaiai descarga solo los ficheros que la NPU de la maquina necesita.
- No se documentan capacidades de tool calling, agentes, vision, audio de entrada ni modo de razonamiento.

## Casos de uso

- Diseno de sonido para videojuegos en equipos sin GPU: generar efectos (explosiones, pasos, ambientes) en portatiles con NPU Ryzen AI o Apple Silicon, descargando solo el paquete de 5-6.8 GB correspondiente.
- Prototipado de bibliotecas de SFX para produccion audiovisual: crear variantes de un efecto a partir de prompts de texto y seleccionar las mejores, con audio a 48 kHz listo para mezcla.
- Aplicaciones de accesibilidad en macOS: sintetizar avisos sonoros o ambientes bajo demanda en Macs con Neural Engine, sin depender de servicios en la nube.
- Herramientas de edicion en Windows on Arm: integrar generacion de efectos en aplicaciones nativas ARM64 aprovechando los contextos QNN precompilados para Snapdragon X y X2.
- Generacion local con privacidad: producir efectos de sonido en el dispositivo sin enviar prompts a APIs externas, util en entornos sanitarios o industriales.
- Investigacion en modelos de difusion de audio: usar las exportaciones cuantizadas (LUT8, IRON, QNN) como referencia para estudiar el impacto de la cuantizacion en la calidad del audio generado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Memoria minima de maquina: 16 GB en todas las plataformas soportadas.
- Memoria en ejecucion: 3 GB en Apple Neural Engine; 5 GB en AMD XDNA2 y Qualcomm Hexagon.
- Descarga por plataforma: 5.1 GB (Core AI), 6.83 GB (AMD XDNA2), 6.91 GB (QNN v73/v81 y ggml Hexagon).
- NPUs soportadas: AMD Ryzen AI XDNA2 (Strix Point y posteriores), Apple Neural Engine (M1 a M5 y variantes c/s/d con Core AI), Qualcomm Hexagon qnn-v73 (Snapdragon X) y qnn-v81 (Snapdragon X2).
- Sistemas operativos: Linux verificado en AMD; Windows mediante XRT no verificado; macOS 27 o superior para Core AI; Windows on Arm para Qualcomm.
- Despliegue: exclusivamente mediante la libreria bonsaiai (`bonsaiai-audio generate -m MOSS-SoundEffect-v2.0`). No es compatible con transformers, llama.cpp ni ONNX.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/salida | Licencia | Disponibilidad |
|---|---|---|---|---|
| MOSS-SoundEffect-v2.0 (bonsaiai, NPU) | 2.8B totales (DiT 1.3B + Qwen3-1.7B + VAE) | Hasta 30 s de audio, 48 kHz mono | Apache-2.0 | Hugging Face, solo via bonsaiai en NPU |
| MOSS-SoundEffect-v2.0 (OpenMOSS-Team, original) | 2.8B totales | Hasta 30 s de audio, 48 kHz mono | Apache-2.0 | Hugging Face, pesos originales |
| Alternativas de text-to-audio de codigo abierto | no disponible | no disponible | no disponible | no disponible |

La unica comparativa directa disponible es con el modelo original de OpenMOSS-Team, del que esta version deriva por cuantizacion. No se dispone de datos de benchmarks para comparar el rendimiento frente a otros modelos de la misma categoria.

## Limitaciones y advertencias

- Ejecucion restringida: los ficheros solo funcionan con la libreria bonsaiai; no son compatibles con transformers, llama.cpp ni ONNX, y el `config.json` no es un config de transformers.
- Dependencia de plataforma: cada exportacion esta ligada a una NPU concreta (XDNA2, Core AI, QNN v73/v81, ggml Hexagon); no hay ruta de ejecucion en GPU generica documentada.
- Soporte de Windows en AMD mediante XRT marcado como no verificado.
- La cuantizacion (LUT8 en DiT para Core AI, exportaciones IRON/QNN/ggml) puede degradar la fidelidad del audio respecto al modelo original; no se publican metricas comparativas.
- No hay informacion sobre sesgos, idiomas de los prompts soportados ni Riesgo de alucinacion en la generacion de audio.
- La licencia Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base y de las herramientas de exportacion de cada fabricante (IRON, Core AI, QNN).
- El repositorio ocupa 27.3 GB en total; el uso en produccion requiere seleccionar solo la carpeta de la plataforma destino.

## Enlaces

- Repositorio Hugging Face (conversion NPU): https://huggingface.co/bonsaiai/MOSS-SoundEffect-v2.0
- Modelo base original: https://huggingface.co/OpenMOSS-Team/MOSS-SoundEffect-v2.0
- Libreria de ejecucion bonsaiai: https://github.com/shibukawa/bonsaiai
