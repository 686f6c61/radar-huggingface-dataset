# bonsaiai/MOSS-SoundEffect-v2.0

## Resumen

MOSS-SoundEffect-v2.0 es un modelo de generacion de efectos de sonido a partir de texto (text-to-audio) desarrollado originalmente por OpenMOSS-Team. Genera hasta 30 segundos de audio mono a 48 kHz a partir de una descripcion textual, con licencia Apache-2.0. La arquitectura combina un transformer de difusion (DiT) de 1.300 millones de parametros como generador, un codificador de texto Qwen3-1.7B en fp16 y un VAE DAC para la decodificacion al dominio de la onda.

El repositorio `bonsaiai/MOSS-SoundEffect-v2.0` no contiene el modelo original en formato transformers, sino una conversion cuantizada del mismo para ejecutarse en unidades de procesamiento neuronal (NPU) mediante la herramienta bonsaiai. Incluye exportaciones especificas para AMD XDNA2 (Ryzen AI), Apple Neural Engine (Core AI) y Qualcomm Hexagon (QNN v73 y v81), ademas de tablas y tokenizador compartidos.

Es relevante para desarrolladores que quieran ejecutar generacion de audio en hardware de consumo con NPU integrada, sin necesidad de GPU dedicada ni de realizar la conversion manualmente. El repositorio pesa 24,3 GB en total, aunque cada maquina descarga solo la carpeta correspondiente a su NPU (entre 5,1 y 6,91 GB segun plataforma).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (diffusion transformer) de 1,3B + codificador de texto Qwen3-1.7B (fp16) + VAE DAC |
| Parametros totales | 1,3B (generador DiT) + 1,7B (codificador de texto) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | LUT8 (DiT), fp16 (codificador de texto y DAC) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors; exportaciones propietarias IRON (AMD), Core AI (Apple), QNN (Qualcomm) |
| Duracion de audio generado | hasta 30 s |
| Frecuencia de muestreo | 48 kHz mono |
| Tamano del repositorio | 24,3 GB |

## Arquitectura y entrenamiento

El modelo original emplea una arquitectura de difusion con un transformer (DiT) de 1.300 millones de parametros como red generativa, condicionada por un codificador de texto Qwen3-1.7B en fp16 que procesa la descripcion textual. La salida latente se decodifica al dominio de la onda mediante un VAE DAC. Esta combinacion permite sintetizar efectos de sonido de hasta 30 segundos a 48 kHz en mono.

El repositorio de bonsaiai no documenta el proceso de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO); esa informacion corresponde a la model card de OpenMOSS-Team, no incluida aqui. La innovacion de esta conversion es la exportacion del modelo a formatos nativos de NPU: IRON para AMD XDNA2, Core AI para Apple Neural Engine (con compilacion anticipada por chip: h13g M1, h14g M2, h15g M3, h16g M4, h17g M5) y contextos QNN compilados para Hexagon v73 y v81. El DiT se cuantiza a LUT8, mientras que el codificador de texto y el DAC permanecen en fp16.

## Capacidades

- Generacion de efectos de sonido a partir de descripcion textual, hasta 30 segundos de duracion.
- Salida de audio mono a 48 kHz.
- Ejecucion en NPU sin GPU dedicada: AMD XDNA2 (Ryzen AI, Strix Point y posteriores), Apple Neural Engine (cualquier Mac con Core AI) y Qualcomm Hexagon (Snapdragon X y X2).
- Descarga selectiva: la herramienta bonsaiai descarga solo la carpeta correspondiente a la NPU de la maquina.
- No soporta tool calling ni function calling (es un modelo text-to-audio, no un LLM conversacional).
- No soporta agentes ni razonamiento multi-paso.
- Capacidades multilingues: no disponible.
- Capacidades especiales: compilacion anticipada por chip en Apple (carpetas `coreai-<chip>`); contextos QNN precompilados para evitar compilacion en el dispositivo.

## Casos de uso

- Diseno de sonido para videojuegos en equipos sin GPU: un desarrollador puede generar efectos de sonido (pasos, impactos, ambientes) directamente en un portatil con Ryzen AI o Apple Silicon, integrando el modelo en el pipeline de assets mediante `bonsaiai-audio generate`.
- Prototipado rapido de audio para produccion audiovisual: con hasta 30 segundos por generacion y 48 kHz, sirve para previsualizar efectos antes de grabarlos o sintetizarlos con herramientas de estudio.
- Generacion de efectos en aplicaciones de escritorio para macOS: la exportacion Core AI permite distribuir una app que sintetiza sonidos en el Neural Engine sin depender de servicios en la nube.
- Aplicaciones Windows on Arm: los paquetes QNN v73/v81 permiten ejecutar el modelo en dispositivos Snapdragon X sin compilar nada, util para herramientas de accesibilidad que generen avisos sonoros.
- Investigacion en sintesis de audio en el borde: permite experimentar con modelos de difusion de audio en hardware de consumo, comparando latencia y calidad entre NPUs.
- Generacion de sonidos bajo demanda en instalaciones interactivas: al ejecutarse localmente y sin conexion, es adecuado para entornos donde la privacidad o la latencia impiden usar APIs en la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Memoria de maquina minima: 16 GB en todas las plataformas soportadas.
- Memoria en ejecucion: 5 GB en AMD XDNA2 y Qualcomm Hexagon; 3 GB en Apple Neural Engine.
- Descarga por plataforma: 6,83 GB en AMD XDNA2, 5,1 GB en Apple Core AI, 6,83 GB en QNN v73 y 6,91 GB en QNN v81.
- AMD: Ryzen AI con NPU XDNA2 (Strix Point y posteriores); Linux verificado, Windows via XRT no verificado.
- Apple: cualquier Mac con Core AI (macOS 27 o posterior); carpetas precompiladas para M1 a M5 y variantes c/s/d.
- Qualcomm: Snapdragon X (qnn-v73) y Snapdragon X2 (qnn-v81) bajo Windows on Arm.
- No requiere GPU dedicada; esta disenado exclusivamente para NPU.
- Despliegue mediante la herramienta bonsaiai (`bonsaiai-audio generate -m MOSS-SoundEffect-v2.0`); no es compatible con transformers, llama.cpp ni ONNX.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Duracion de audio | Licencia | Ejecucion en NPU |
|---|---|---|---|---|
| MOSS-SoundEffect-v2.0 (bonsaiai) | 1,3B DiT + 1,7B texto | hasta 30 s, 48 kHz | Apache-2.0 | Si (AMD, Apple, Qualcomm) |
| OpenMOSS-Team/MOSS-SoundEffect-v2.0 | 1,3B DiT + 1,7B texto | hasta 30 s, 48 kHz | Apache-2.0 | No (formato original) |
| Alternativas text-to-audio de proposito general | no disponible | no disponible | no disponible | no disponible |

La comparativa directa con otros modelos text-to-audio no esta disponible en la informacion proporcionada. La diferencia principal frente al modelo base de OpenMOSS-Team es la conversion a formatos de NPU y la cuantizacion del DiT a LUT8.

## Limitaciones y advertencias

- El repositorio solo funciona con la herramienta bonsaiai; no es compatible con transformers, llama.cpp ni ONNX, y el `config.json` no es un config de transformers.
- La cuantizacion LUT8 del DiT puede degradar la calidad del audio respecto al modelo original en fp16; no se documenta la magnitud de esa perdida.
- Solo genera audio mono a 48 kHz; no soporta estereo ni otras frecuencias de muestreo segun la informacion disponible.
- Limite de 30 segundos por generacion.
- No se documentan sesgos ni riesgos de alucinacion para este modelo de audio; como modelo generativo, puede producir sonidos que no correspondan fielmente a la descripcion.
- Idiomas soportados no disponibles: se desconoce si las descripciones textuales deben estar en ingles u otro idioma.
- La licencia Apache-2.0 permite uso comercial, pero la conversion deriva de los pesos originales y queda sujeta a la misma licencia.
- El soporte de Windows via XRT en AMD no esta verificado; solo Linux esta comprobado.
- La compilacion en Apple para chips sin carpeta precompilada ocurre en el primer uso, lo que anade latencia inicial.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/bonsaiai/MOSS-SoundEffect-v2.0
- Modelo base: https://huggingface.co/OpenMOSS-Team/MOSS-SoundEffect-v2.0
- Herramienta bonsaiai: https://github.com/shibukawa/bonsaiai
