# L3Digital/Hy4.1-Flash-Uncensored-NVFP4-Basalt

## Resumen

Hy4.1-Flash-Uncensored-NVFP4-Basalt es un empaquetado en formato NVFP4 del modelo Hy4.1-flash de Tencent, un transformer de mezcla de expertos (MoE) de 220.000 millones de parametros con capacidad de lectura de texto e imagenes. El paquete lo distribuye L3Digital y parte de la edicion "Uncensored" de philbert440, una abliteracion sobre el modelo original, junto con los expertos en 4 bits ajustados por Xylolabs sobre los pesos de Tencent.

El modelo resuelve el despliegue de un MoE de gran tamano en una sola GPU NVIDIA Blackwell: el archivo unico de 146,3 GiB (157,1 GB) incluye expertos por enrutamiento en NVFP4, el resto de pesos en BF16 y el codificador de vision, con un consumo medido de 86,1 GiB de VRAM tras la carga a una ventana de 262.144 tokens en una RTX PRO 6000 Blackwell de 96 GB. Mantiene una longitud de contexto nativa de 1.048.576 tokens, modo de razonamiento activable, llamadas a herramientas y vision sencilla.

Es relevante porque demuestra que un modelo de 220.000 millones con vision y un millon de tokens de contexto puede ejecutarse en hardware Blackwell consumer-prosumer con cuantizacion de expertos en NVFP4, aunque la validacion publicada es preliminar: el autor declara que no se han medido tasas de rechazo, precision, fidelidad ni velocidad, y no se conoce ningun test externo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE) con 42 capas, capas Engram y codificador de vision |
| Parametros totales | 220.000 millones (64.000 millones en tabla de busqueda) |
| Parametros activos | 12.000 millones (cifra de la model card de Tencent) |
| Longitud de contexto | 1.048.576 tokens nativos; servido en este empaquetado a 262.144 tokens (prompt mas largo con respuesta verificada: 130.982 tokens) |
| Tipos de cuantizacion | NVFP4 (expertos enrutados a 4 bits), BF16 para el resto de pesos y el codificador de vision |
| Idiomas soportados | No disponible |
| Licencia | tencent-hy-license (etiqueta "other") |
| Formato de pesos | Paquete Basalt (`.basalt`), archivo unico de 157.053.758.711 bytes |

## Arquitectura y entrenamiento

El modelo basal Hy4.1-flash de Tencent es un MoE de 42 capas con 220.000 millones de parametros totales, de los cuales 64.000 millones residen en una tabla de busqueda y 12.000 millones se activan por token. Incorpora capas Engram (cuatro tablas de busqueda enteras, excluidas del analisis de tensores editados) y un codificador de vision que procesa imagenes junto con texto.

La edicion de philbert440 no es un fine-tune sino una abliteracion: se extrae una direccion de rechazo a una fuerza de 0,85 modificando 125 matrices fuera de los expertos enrutados (42 `o_proj` de atencion, 41 matrices de salida de expertos enrutados en las capas 1 a 41, 41 down-projections de expertos compartidos en las capas 1 a 41 y una down-projection adicional en la capa 0 sin expertos). Los cambios afectan de media en medianas del 1,3 % al 1,6 % del tamano de cada matriz, con la longitud de cada fila conservada dentro de un 0,07 %. Los expertos enrutados no se tocan: este paquete reutiliza los expertos NVFP4 que Xylolabs ajusto sobre los pesos originales de Tencent. No se indica en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO para el modelo basal. El modelo incluye un drafter nativo DFly2.1 (decodificacion especulativa) que este empaquetado no incluye; Basalt 0.11.0 recurre a prompt lookup por defecto.

## Capacidades

- Generacion de texto con modo de razonamiento activable y desactivable (thinking on/off).
- Entrada de imagenes y texto (pipeline `image-text-to-text`) mediante el codificador de vision incluido en el paquete.
- Llamadas a herramientas y funciones (tool calling), verificadas en las comprobaciones de configuracion del paquete.
- Razonamiento de multiples pasos y flujos de agente, segun la model card del modelo basal.
- Capacidad multilingue: la model card no lista idiomas soportados; no disponible.
- Edicion "uncensored/abliterated": eliminacion de una direccion de rechazo para reducir negativas, con las tasas de rechazo sin medir en este empaquetado.

## Casos de uso

- Atencion al cliente con imagenes: el modelo gestiona conversaciones multi-turno con hasta 262.144 tokens en este empaquetado (un millon nativos), por lo que puede sostener historiales largos y anexar capturas o documentos escaneados.
- Analisis de documentos extensos con vision: revision de contratos, informes o expedientes de mas de 100.000 tokens con paginas como imagen, aprovechando la ventana nativa del modelo.
- Automatizacion de agentes de codigo: calles a herramientas y razonamiento multi-paso permitting en pipelines CI/CD con un modelo abliterated que reduzca negativas infundadas, siempre con las salvedades de la seccion de limitaciones.
- Sistemas de investigacion y asistencia con contexto de libro completo: prompts de hasta 130.982 tokens con respuesta verificada en las comprobaciones del paquete.
- Despliegue local en estacion de trabajo Blackwell: inferencia en una sola RTX PRO 6000 de 96 GB sin offloading de expertos a RAM, util para entornos air-gapped o de investigacion con requisitos de privacidad.
- Evaluacion de tecnicas de abliteracion: comparar las salidas del paquete frente a Hy4.1-flash original y a las otras ediciones potenciadas (Unbound-v1.0 y abliterated) en tareas de rechazo, utilidad y fidelidad.
- Prototipado en produccion con NVFP4: medir el coste real de la cuantizacion de expertos en 4 bits sobre un MoE de 220.000 millones antes de pasar a un despliegue mayor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El autor declara explicitamente que no se han medido tasas de rechazo, precision, fidelidad, tool calling ni velocidad de este empaquetado, y que las cifras de rechazo y precision de la model card del modelo base corresponden a otra compilacion y no han sido verificadas por terceros.

| Comprobacion | Resultado | Detalle |
|---|---|---|
| Comprobaciones de configuracion | 15 aprobadas, 2 discrepantes | Las 2 discrepancias afectan a la decodificacion especulativa (drafting) segun el script del autor |
| Prompt mas largo con respuesta verificada | 130.982 tokens | Sobre un limite servido de 262.144 |
| Memoria tras carga | 86,1 GiB VRAM y 2,9 GiB RAM host | RTX PRO 6000 Blackwell de 96 GB, contexto 262.144, cache FP16 |
| Tasas de rechazo, precision, velocidad | No medidas | Pendientes segun la model card |

## Requisitos de hardware

- GPU obligatoria: NVIDIA Blackwell (la cuantizacion NVFP4 requiere esta generacion).
- VRAM estimada: 86,1 GiB tras la carga a 262.144 tokens con cache FP16, mas 2,9 GiB de RAM host; el archivo pesa 146,3 GiB en disco.
- GPU recomendada: RTX PRO 6000 Blackwell de 96 GB (configuracion verificada). Cabe en tarjetas Blackwell con al menos ~90 GB de VRAM disponibles.
- No cabe en GPUs consumer estandar: ni una RTX 4090 (24 GB) ni otras tarjetas de 24-48 GB pueden alojar este paquete; la alternativa Q8_0 del mismo autor requiere 92,1 GiB de VRAM mas 65,2 GiB de expertos en RAM, lo que tampoco cabe.
- Motor de despliegue: Basalt compilado con la familia `hy4flash` (probado en 0.11.0), ya sea con `BASALT_MODELS` incluyendo `hy4flash` o con el valor `all` por defecto del Dockerfile de Basalt.
- Decodificacion especulativa: sin drafter DFly2.1; solo prompt lookup por defecto.
- Latencia y throughput: no disponibles (no medidos por el autor).

## Comparativa con modelos similares

| Modelo | Parametros | Cuantizacion | Contexto | VRAM verificada | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Hy4.1-Flash-Uncensored-NVFP4-Basalt (este) | 220B totales / 12B activos | NVFP4 en expertos, BF16 en el resto | 1.048.576 nativos, servido a 262.144 | 86,1 GiB en RTX PRO 6000 96 GB | tencent-hy-license | Paquete Basalt unico de 146,3 GiB |
| Hy4.1-Flash-Uncensored-Q8_0-Basalt | 220B / 12B activos | Q8_0 en expertos | No disponible | 92,1 GiB VRAM mas 65,2 GiB en RAM | tencent-hy-license | Paquete Basalt de 215,5 GiB |
| Hy4.1-flash-Unbound-v1.0-Q8_0-Basalt | 220B / 12B activos | Q8_0 en expertos | No disponible | No disponible | tencent-hy-license | Paquete Basalt |
| Hy4.1-flash-abliterated-GPTQ-NVFP4-Basalt | 220B / 12B activos | NVFP4 en expertos | No disponible | No disponible | tencent-hy-license | Paquete Basalt |
| Hy4.1-flash original (tencent/Hy4.1-flash) | 220B / 12B activos | BF16 | 1.048.576 nativos | No disponible | tencent-hy-license | Pesos originales en Hugging Face |

El autor indica que las comparaciones de calidad y velocidad entre las distintas versiones no se han medido todavia.

## Limitaciones y advertencias

- Validacion preliminar: solo se ha comprobado que el paquete se convierte, carga y responde; no hay mediciones de rechazo, precision, fidelidad, tool calling ni velocidad, y no se conoce ningun test externo.
- Riesgo de alucinacion: no cuantificado para este empaquetado; la abliteracion puede degradar la calibracion y la utilidad del modelo.
- Sesgos: no disponible; la model card no documenta analisis de sesgos.
- Idiomas: no disponible; la model card no enumera lenguas soportadas.
- Licencia: `tencent-hy-license` (etiqueta "other"), con las condiciones y restricciones comerciales que establezca dicho archivo; conviene revisar `LICENSE` y `NOTICE` incluidos en el paquete y las condiciones de Tencent para el modelo basal antes de usarlo en produccion.
- Independencia: conversion no oficial de L3Digital, sin respaldo de Tencent, philbert440, Xylolabs ni del autor de Basalt.
- Hardware restringido: requiere GPU NVIDIA Blackwell y el motor Basalt compilado con `hy4flash`; no es ejecutable en GPUs consumer de 24-48 GB ni en stacks estandar como vLLM, llama.cpp u Ollama.
- Sin drafter: la decodificacion especulativa con DFly2.1 no esta soportada por el convertidor de Basalt 0.11.0; solo prompt lookup, por lo que el rendimiento con contexto largo puede ser inferior al del modelo original.
- Contexto reducido en este empaquetado: se sirve a 262.144 tokens aunque el modelo nativo soporta 1.048.576, por lo que el usuario no dispone de la ventana completa.
- Vision limitada a "imagenes sencillas" segun las comprobaciones de configuracion del autor, no a tareas multimodales complejas.
- Riesgo etico y de cumplimiento: la eliminacion de la direccion de rechazo puede producir contenido sensible sin filtrar; se recomienda moderacion externa en despliegues publicos.

## Enlaces

- Hugging Face (paquete): https://huggingface.co/L3Digital/Hy4.1-Flash-Uncensored-NVFP4-Basalt
- Modelo base sin cuantizar de philbert440: https://huggingface.co/philbert440/Hy4.1-Flash-Uncensored
- Modelo original de Tencent: https://huggingface.co/tencent/Hy4.1-flash
- Expertos NVFP4 de Xylolabs: https://huggingface.co/Xylolabs/Hy4.1-flash-Basalt
- Repositorio de Basalt: https://github.com/jesdga95/basalt
- Paquete Q8_0 del mismo autor: https://huggingface.co/L3Digital/Hy4.1-Flash-Uncensored-Q8_0-Basalt
- Paquete Hy4.1-flash-Unbound-v1.0-Q8_0-Basalt: https://huggingface.co/L3Digital/Hy4.1-flash-Unbound-v1.0-Q8_0-Basalt
- Paquete Hy4.1-flash-abliterated-GPTQ-NVFP4-Basalt: https://huggingface.co/L3Digital/Hy4.1-flash-abliterated-GPTQ-NVFP4-Basalt
- Coleccion Basalt Model Packs: https://huggingface.co/collections/L3Digital/l3digital-basalt-model-packs-6b26c418c84a04a63bc61e29
