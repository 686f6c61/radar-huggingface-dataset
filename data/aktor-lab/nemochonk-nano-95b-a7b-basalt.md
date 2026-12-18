# aktor-lab/NemoChonk-Nano-95B-A7B-Basalt

## Resumen

NemoChonk-Nano-95B-A7B-Basalt es un paquete de pesos en formato Basalt de un solo archivo (`.basalt`, 61,92 GB) que reempaqueta de forma bit-exacta el modelo base `mistralai/NemoChonk-Nano-95B-A7B-Preview` de Mistral. Lo publica aktor-lab (Lasse / Maxrio9 y Niklas Lenz / Nipale-ai, coautores al 50 %) y su proposito es ofrecer el modelo en un unico contenedor optimizado para GPUs NVIDIA Blackwell (`sm_120` y `sm_121`), sin perdida por recuantizacion.

El modelo base es un transformer de tipo Mixture-of-Experts (MoE) con 95B parametros totales y 7B activos, orientado a generacion de texto y con soporte de decodificacion especulativa mediante prediccion multi-token (MTP). El reempaquetado emplea cuantizacion microscalada MXFP4/MXFP8 y se dirige a hardware Blackwell: RTX PRO 6000 de 96 GB (`sm_120`) y DGX Spark GB10 de 128 GB (`sm_121`).

Su relevancia radica en que proporciona un artefacto reproducible y verificable (hash SHA-256 publicado, receta y guia de compilacion en GitHub) para desplegar un MoE de 95B en GPUs de escritorio o estaciones de trabajo Blackwell, algo que normalmente exige infraestructura de centro de datos. La licencia de los pesos es la Mistral 5 Ecosystem Open-Weight License, distinta de la licencia MIT que cubre las recetas y la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) tipo transformer, con prediccion multi-token (MTP) |
| Parametros totales | 95B |
| Parametros activos | 7B |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP4 y MXFP8 (microscalado); el pack es bit-exacto respecto al modelo base |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (`2026 - Mistral`); recetas y model card bajo MIT |
| Formato de pesos | Basalt (`.basalt`, archivo unico de 61.918.589.327 bytes / 57,67 GiB) |
| SHA-256 del archivo | `7588a5375e0783a0f781ad0c5420c9f14c2156c8bb26ce5c449882dd6753ebe5` |
| Hardware objetivo | NVIDIA Blackwell `sm_120` (RTX PRO 6000 96 GB) y `sm_121` (DGX Spark GB10 128 GB) |
| Modelo base | `mistralai/NemoChonk-Nano-95B-A7B-Preview` |
| Libreria | basalt |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo base sigue una arquitectura Mixture-of-Experts con 95B parametros totales y 7B activos por token, lo que permite un coste de inferencia cercano al de un modelo denso de 7B manteniendo la capacidad representacional de un modelo de 95B. Incorpora prediccion multi-token (MTP), una tecnica de decodificacion especulativa que predice varios tokens por paso para reducir la latencia de generacion. El paquete Basalt anade cuantizacion microscalada MXFP4/MXFP8 orientada a los formatos nativos de tensor de las GPUs Blackwell.

El proceso de reempaquetado es bit-exacto: el autor reporta una divergencia de distribucion de salida de `KL = 3.229e-07` medida sobre el vocabulario completo de 262.144 tokens, es decir, cero perdida por recuantizacion respecto al modelo original. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO, ya que la model card del paquete Basalt no los detalla y solo remite al modelo base de Mistral.

## Capacidades

- Generacion de texto autoregresiva en modo `text-generation`.
- Razonamiento y generacion de codigo y matematicas: capacidades heredadas del modelo base MoE, aunque no se documentan resultados especificos.
- Decodificacion especulativa mediante MTP para acelerar la generacion.
- Inferencia en precision microscalada MXFP4/MXFP8 con tensores nativos de Blackwell.
- Capacidades multilingues: no documentadas en la informacion disponible.
- Soporte de tool calling, agentes, vision o audio: no documentado en la informacion disponible.

## Casos de uso

- Despliegue local en estacion de trabajo Blackwell: cargar el archivo unico `.basalt` en una RTX PRO 6000 de 96 GB para servir un MoE de 95B sin infraestructura de centro de datos, aprovechando la cuantizacion MXFP4/MXFP8 nativa.
- Inferencia en DGX Spark GB10: el paquete esta verificado para `sm_121` con 128 GB de memoria unificada, lo que permite ejecutar el modelo completo en un dispositivo de escritorio de bajo consumo.
- Reproduccion y auditoria de pesos: el SHA-256 publicado y la receta en GitHub permiten verificar la integridad del artefacto y reproducir el reempaquetado bit-exacto en pipelines de validacion de modelos.
- Evaluacion comparativa de cuantizacion: al mantener `KL = 3.229e-07` frente al original, sirve como referencia para medir el impacto de MXFP4/MXFP8 en tareas de generacion de texto.
- Generacion de texto de alto rendimiento: con 7B parametros activos y MTP, es adecuado para servicios de completado de texto con requisitos de latencia ajustados en hardware Blackwell.
- Prototipado de aplicaciones sobre modelos Mistral: al ser un reempaquetado del modelo base, permite desarrollar y probar aplicaciones compatibles con la familia NemoChonk antes de pasar a produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato cuantitativo reportado es la fidelidad del reempaquetado: `KL = 3.229e-07` sobre el vocabulario completo de 262.144 tokens respecto al modelo base `mistralai/NemoChonk-Nano-95B-A7B-Preview`.

## Requisitos de hardware

- VRAM estimada: el archivo ocupa 61,92 GB (57,67 GiB), por lo que se requiere al menos esa cantidad de memoria para cargarlo completo; el autor simula un escenario de 32 GB con offload mediante limite de VRAM.
- GPUs recomendadas: NVIDIA Blackwell `sm_120` (RTX PRO 6000 96 GB) y `sm_121` (DGX Spark GB10 128 GB).
- GPU de consumo: no cabe en GPUs de consumo convencionales (por ejemplo, RTX 4090 de 24 GB) sin offload agresivo, y el formato Basalt esta orientado a Blackwell, por lo que no se documenta soporte en arquitecturas anteriores.
- Opciones de despliegue: libreria `basalt` (indicada en los metadatos del repositorio); no se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Basalt | 95B totales / 7B activos (MoE) | no disponible | Mistral 5 Ecosystem Open-Weight License | Hugging Face (aktor-lab) |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95B totales / 7B activos (MoE) | no disponible | Mistral 5 Ecosystem Open-Weight License | Hugging Face (Mistral) |
| Otros MoE de ~100B | no disponible | no disponible | no disponible | no disponible |

El unico comparable directo documentado es el modelo base de Mistral del que deriva; la diferencia principal es el formato (Basalt unico con cuantizacion MXFP4/MXFP8 para Blackwell frente a los pesos originales) y la ausencia de perdida por recuantizacion.

## Limitaciones y advertencias

- Restriccion de hardware: el formato Basalt esta dirigido exclusivamente a NVIDIA Blackwell (`sm_120` y `sm_121`); no se documenta funcionamiento en arquitecturas anteriores.
- Licencia: los pesos estan sujetos a la Mistral 5 Ecosystem Open-Weight License, con condiciones que deben revisarse antes de cualquier uso comercial; las recetas y la model card son MIT, pero no los pesos.
- Riesgo de alucinacion: no documentado en la informacion disponible, aunque es inherente a los modelos de generacion de texto.
- Sesgos conocidos: no documentados.
- Idiomas soportados: no disponibles, lo que impide garantizar cobertura multilingue.
- Longitud de contexto: no disponible, lo que limita la planificacion de aplicaciones con ventanas largas.
- Soporte de tool calling y agentes: no documentado.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: el ecosistema y la comunidad de soporte son minimos, lo que aumenta el riesgo de mantenimiento en produccion.
- El escenario de 32 GB con offload es una simulacion mediante limite de VRAM, no una configuracion de produccion documentada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aktor-lab/NemoChonk-Nano-95B-A7B-Basalt
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Licencia de los pesos: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview/blob/main/LICENSE.md
- Recetas, guia de compilacion y verificacion: https://github.com/aktor-lab/NemoChonk-95B-Basalt
- Todos los modelos del autor: https://huggingface.co/aktor-lab
- Perfiles de los autores: https://x.com/lasse_ai y https://x.com/niklaslenz_ai
