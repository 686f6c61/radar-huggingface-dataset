# bpx03/DeepSeek-V4.1-Flash-1214-UD-IQ2_XXS-QEngine

## Resumen
Este repositorio es un paquete GGUF cuantizado de DeepSeek-V4.1-Flash-1214 (modelo MoE desarrollado por DeepSeek) adaptado especificamente al motor de inferencia QEngine por el usuario bpx03. No es un modelo nuevo: es una redistribucion optimizada del checkpoint oficial combinada con cuantizaciones de Unsloth, pensada para ejecutar un modelo de 756.793.624.288 parametros totales en tres GPUs de consumo de 24 GB (RTX 3090/4090) apoyandose en unos 170 GB de RAM del host.

El paquete separa el modelo en cuatro bloques: expertos enrutados en IQ1_S/IQ2_XXS/IQ2_XS/IQ2_S/Q2_K/IQ3_XXS (2,31 bits por peso de media), resto de pesos en Q8_0 con normas y router en F32/BF16, tablas n-gram de Engram en Q6_K y un drafter DSpark para decodificacion especulativa. El repositorio ocupa 343,7 GB en total, y quienes ya dispongan del UD-IQ2_XXS de Unsloth solo necesitan descargar 178,4 GB adicionales.

Su relevancia practica es que hace viable probar un MoE de 756B en hardware de consumo mediante offloading selectivo de expertos a VRAM y RAM, algo que llama.cpp no puede cargar por los encabezados y el layout propietario de las tablas n-gram.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (transformer disperso, segun modelo base DeepSeek-V4.1-Flash-1214); incluido drafter DSpark para decodificacion especulativa |
| Parametros totales | 756.793.624.288 (~756,8B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la informacion proporcionada (se mencionan prompts de 100K y 138K tokens en pruebas) |
| Tipos de cuantizacion | IQ1_S, IQ2_XXS, IQ2_XS, IQ2_S, Q2_K, IQ3_XXS (expertos enrutados, media 2,31 bits/peso); Q8_0 (resto de pesos); Q6_K (tablas Engram); F32/BF16 (normas, router, tensores pequenos); MXFP4 para expertos del drafter |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (formato QEngine, con encabezados adaptados; no compatible con llama.cpp) |

## Arquitectura y entrenamiento
El modelo base es DeepSeek-V4.1-Flash-1214, un Mixture-of-Experts de DeepSeek con 756,8B parametros totales. Este paquete no entrena nada nuevo: reorganiza el checkpoint para QEngine, dividiendo el modelo en cuatro componentes: expertos enrutados (165,3 GB, de los cuales 156,9 GB son expertos cuantizados por Unsloth a 2,31 bits ponderados), una parte de pesos densos y metadatos (9,2 GB en Q8_0, con tokenizer y chat template copiados del repo de Unsloth), tablas n-gram de Engram (161,3 GB en Q6_K, una por tabla) y un drafter DSpark (8,0 GB) derivado de los tensores `mtp.*` del checkpoint original para decodificacion especulativa.

La modificacion tecnica clave respecto al GGUF de Unsloth es minima en bytes pero critica en cabeceras: `split.count` pasa de 6 a 7 ficheros y los tensores no-expertos se renombran con el prefijo `x` porque QEngine los toma siempre del fichero 1. El autor verifica que los datos de tensores de Unsloth son identicos byte a byte (4 de 4 hashes SHA-256 coinciden tras restaurar los encabezados). Se desconoce el detalle de datos de entrenamiento (tokens, RLHF/DPO) del modelo base a partir de esta informacion.

## Capacidades
- Generacion de texto conversacional en ingles mediante chat template incluido (pipeline `text-generation`, tag `conversational`).
- Razonamiento y generacion de codigo: el autor reporta 98 tok/s en codigo y 65 tok/s en prosa sobre dos RTX 3090.
- Inferencia eficiente via MoE disperso: QEngine llena la VRAM libre con los expertos previstos de mayor uso y reajusta dinamicamente (en su maquina: 5.354 de 15.360 expertos, 53 GB).
- Decodificacion especulativa con el drafter DSpark incluido.
- Contexto largo: se han probado prompts de hasta 100K tokens en carga normal y 138K en configuracion de cuatro GPU (algo mas lento que con tres).
- Capacidad multilingue: no disponible como dato estructurado; solo se menciona idioma ingles en la informacion.
- Soporte de tool calling / function calling / agentes: no disponible en la informacion proporcionada.
- Vision, audio, modo thinking: no disponible en la informacion proporcionada.

## Casos de uso
- Pruebas de evaluacion de DeepSeek-V4.1 en hardware de consumo: un investigador puede correr el modelo completo en 3x RTX 3090/4090 (72 GB VRAM) mas ~170 GB de RAM libre, sin alquilar GPUs A100/H100, con una sola descarga de 343,7 GB o 178,4 GB si ya tiene los ficheros de Unsloth.
- Experimentacion universitaria o de laboratorio con presupuesto de GPU limitado: el motor reparte expertos en VRAM y deja en RAM los no usados, permitiendo inferencia local de un 756B en un workstation.
- Generacion de codigo asistida de alto rendimiento en local: el drafter DSpark eleva el throughput; el autor cita 98 tok/s en codigo sobre dos RTX 3090, adecuado para pilotos de autocompletado con datos que no salen del entorno.
- Prototipado de aplicaciones conversacionales de contexto largo: con prompts probados de 100K tokens y Limites de 138K en cuatro tarjetas, sirve para experimentar con resumenes de documentos extensos o codebases grandes sin depender de API externas.
- Benchmarking de decodificacion especulativa: el paquete incluye pesos y drafter separados, lo que lo hace ideal para comparar ganancias de especulacion frente a inferencia sin drafter.
- Formacion y demostraciones tecnicas: articulos o charlas sobre tecnicas de cuantizacion mixta (IQ1_S a Q6_K) y offloading por expertos pueden reproducir las cifras reportadas por el autor con los mismos scripts (`gguf_set.py check`).
- Rehosting eficiente: quien ya tiene el UD-IQ2_XXS de Unsloth puede convertir sus ficheros con `gguf_set.py assemble` en btrfs/XFS sin espacio extra y obtener el set QEngine completo.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

Solo hay cifras de throughput reportadas por el autor: 98 tok/s en codigo y 65 tok/s en prosa con dos RTX 3090 y `DSV4_NC=2`; en cuatro RTX 3090 las respuestas fueron entre un 3 % y un 29 % mas rapidas que con tres, pero un prompt de 138K tokens un 5 % mas lento.

## Requisitos de hardware
- VRAM: minimo 3 GPUs NVIDIA de 24 GB (RTX 3090, 3090 Ti o 4090; probado sobre 3090). Configuracion experimental con 2 GPUs de 24 GB desde QEngine 2.7.1 (`DSV4_NC=2`). Usuarios han ejecutado el modelo en RTX 5080 de 16 GB.
- RAM del host: ~170 GB libres (necesario porque los expertos no caben en VRAM y se hacen offload).
- Almacenamiento: 343,7 GB para descarga completa; 178,4 GB si ya se dispone del UD-IQ2_XXS de Unsloth. En btrfs o XFS del mismo sistema de ficheros la reunion es sin copia; en otro caso hay que elegir `--mode copy` (+165,3 GB) o `--mode inplace`.
- GPU recomendadas: RTX 3090/3090 Ti/4090 (3 para uso normal, 4 opcionales con `DSV4_NC=4` o `DSV4_NC=2` en modo experimental). Las RTX 5000 no tienen soporte nativo en QEngine: el driver traduce el codigo.
- Despliegue: exclusivamente con QEngine 2.5.0 o posterior (2.7.1 para imagenes y dos tarjetas). No es cargable en llama.cpp ni programas similares por el formato de encabezados y tabla n-gram; para esos casos el autor recomienda `unsloth/DeepSeek-V4.1-Flash-1214-GGUF`.
- Comandos de despliegue: `hf download bpx03/... --local-dir ...`, `python3 gguf_set.py check ...`, `server/run.sh 8080 --model .../UD-IQ2_XXS`.
- Latencia y throughput: 98 tok/s en codigo y 65 tok/s en prosa con dos RTX 3090 (autor). P2P GPU recomendado no obligatorio.
- Nota sobre memoria: `MemAvailable` mencionado como ~170 GB en pruebas con prompts de 100K tokens. QEngine llena la VRAM libre con ~5.354 de 15.360 expertos (53 GB) y adapta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bpx03/DeepSeek-V4.1-Flash-1214-UD-IQ2_XXS-QEngine (este) | 756,8B | no disponible | 98 tok/s codigo / 65 prosa con 2x RTX 3090 | MIT | Requiere QEngine >=2.5.0 |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 (original) | 756,8B (mismo base) | no disponible | no disponible | no disponible | Pesos BF16 completos |
| unsloth/DeepSeek-V4.1-Flash-1214-GGUF (UD-IQ2_XXS) | 756,8B | no disponible | no disponible | no disponible | GGUF estandar, compatible con llama.cpp y similares |
| Otros MoE cuantizados comparables (p. ej. DeepSeek-V3 cuantizado) | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- Formato propietario QEngine: no se carga en llama.cpp ni derivados (encabezados adaptados, tablas n-gram con layout propio). Si se espera un GGUF portatil, esta version no es la adecuada.
- Dependencia de version: cualquier version de QEngine anterior a 2.5.0 falla al cargar; dos GPUs e imagenes requieren 2.7.1.
- Requisitos de RAM muy altos: ~170 GB libres de hostson inevitables con 3x 24 GB de VRAM; no es un modelo ejecutable en un portatil.
- Riesgo de alucinacion y sesgos: inherentes al modelo base DeepSeek-V4.1; no se documentan en esta informacion.
- Idiomas: la tarjeta solo menciona capacidades conversacionales en ingles; no se garantiza calidad multilingue.
- Rendimiento en GPU no soportadas: RTX 5000 depende de traduccion del driver y no esta verificado por el autor.
- Advertencia importante de integridad: comprovado que los tensores de Unsloth son identicos byte a byte solo tras aplicar `gguf_set.py restore`; si se mezclan manualmente ficheros de distintos repos puede fallar la carga por nombres duplicados de tensores.
- Datos ausentes en la ficha: activos, contexto oficial, benchmarks, licencia del modelo base. No se han inventado.
- Repositorio comunitario: solo 2 likes y 4.037 descargas; no hay validacion independiente publicada en la informacion.

## Enlaces
- Repositorio principal: https://huggingface.co/bpx03/DeepSeek-V4.1-Flash-1214-UD-IQ2_XXS-QEngine
- Modelo base oficial: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Cuantizaciones GGUF de Unsloth (recomendadas para llama.cpp): https://huggingface.co/unsloth/DeepSeek-V4.1-Flash-1214-GGUF
- Revision concreta UD-IQ2_XXS usada: https://huggingface.co/unsloth/DeepSeek-V4.1-Flash-1214-GGUF/tree/d84dcdef7b153330554f89c54070152486b12b8f/UD-IQ2_XXS
- Motor QEngine: https://github.com/bpx03/QEngine
- Documentacion de despliegue del modelo en QEngine: https://github.com/bpx03/QEngine/blob/main/docs/models/deepseek-v4.1-flash.md
- Seccion de dos GPUs: https://github.com/bpx03/QEngine/blob/main/docs/models/deepseek-v4.1-flash.md#two-cards
- Seccion de cuatro GPUs: https://github.com/bpx03/QEngine/blob/main/docs/models/deepseek-v4.1-flash.md#four-cards
