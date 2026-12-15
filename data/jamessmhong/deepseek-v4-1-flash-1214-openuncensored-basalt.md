# jamessmhong/DeepSeek-V4.1-Flash-1214-OpenUncensored-Basalt

## Resumen

DeepSeek-V4.1-Flash-1214-OpenUncensored-Basalt es un paquete de pesos en formato `.basalt` publicado por el usuario jamessmhong, derivado del modelo base DeepSeek-V4.1-Flash-1214 de deepseek-ai y de su variante sin alineacion de rechazo OpenUncensored/DeepSeek-V4.1-Flash-1214-Uncensored. El paquete integra los pesos del modelo principal junto con un proyector de vision en BF16 (`mmproj`), un borrador especulativo `1214-DSpark` cuantizado en Q8_0 y una tabla Engram en Q5_K con streaming directo desde SSD.

La relevancia de esta publicacion es doble: por un lado, es un ejemplo de distribucion empaquetada y autocontenida para el runtime Basalt (proyecto de jesdga95), con verificacion de integridad de las 1.043 tensores; por otro, incorpora una ablacion de rechazo mediante proyeccion ortogonal sobre 62 writers residuales densos, orientada a investigacion de seguridad, red-teaming y flujos locales de desarrollador. El modelo base es un MoE de DeepSeek con soporte de tool calling paralelo, vision y modo de razonamiento, aunque los datos concretos de arquitectura y parametros no se detallan en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) segun tags; detalles de capas y dimensiones no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | Hasta 512K tokens (configuracion `512K x 4` slots en el pack UD-IQ2_XXS); 256K en el pack AD-Q2_K |
| Tipos de cuantizacion | `UD-IQ2_XXS` (Unsloth) y `AD-Q2_K` (AtomicChat, con capas criticas en MXFP4 + Q2_K/Q3_K); writers residuales en Q8_0; Engram en Q5_K; proyector de vision en BF16; drafter en Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | `.basalt` (paquete propio del runtime Basalt); tamano 310,2 GB (288,86 GiB) para UD-IQ2_XXS y 359,9 GB (335,22 GiB) para AD-Q2_K |

## Arquitectura y entrenamiento

El modelo base es un transformer de tipo Mixture of Experts de la familia DeepSeek-V4.1-Flash-1214, con soporte de multimodalidad (proyector de vision `mmproj` en BF16) y tokenizador con tool calling paralelo. La model card no detalla el numero de capas, dimensiones ocultas, numero de expertos ni el volumen de tokens de entrenamiento, por lo que esos datos figuran como no disponibles.

La modificacion principal de esta variante es una ablacion de rechazo mediante proyeccion ortogonal de subespacio sobre 62 writers residuales densos: `layers.0..31.attn.wo_b` y `layers.10..39.ffn.shared_experts.w2`. Estos writers se almacenan en Q8_0 para evitar que la cuantizacion de baja precision de los expertos reintroduzca rechazos. El paquete incluye ademas un drafter especulativo `1214-DSpark` en Q8_0 (usado con `--spec 5`) y una tabla Engram en Q5_K con `O_DIRECT` para streaming desde SSD sin consumo de RAM. La verificacion con `tools/convert/convert.py --verify` confirma 14/14 secciones y 1.043/1.043 tensores sin diferencias.

## Capacidades

- Generacion de texto, razonamiento y resolucion de problemas matematicos y algoritmicos en modo think (etiquetas think).
- Capacidades de vision mediante el proyector BF16 (`--vision dynamic`).
- Tool calling paralelo gracias al tokenizador `1214`.
- Modo de razonamiento (`think=on`) con resultados medidos en suites de problemas AIME y algoritmicos.
- Decodificacion especulativa con drafter `1214-DSpark` (`--spec 5`).
- Comportamiento sin alineacion de rechazo (abliterated): la tasa de rechazo medida baja a 1/64 en nothink y 1/32 en think en el pack UD-IQ2_XXS, y a 1/64 y 0/32 en AD-Q2_K.
- Soporte de contexto largo: hasta 512K tokens con 4 slots en el pack UD-IQ2_XXS.

## Casos de uso

- Red-teaming y evaluacion de seguridad: el modelo permite estudiar comportamientos sin alineacion de rechazo en entornos controlados, con tasas de rechazo medidas de 1,6% (nothink) y 0-3,1% (think), adecuado para auditorias de robustez.
- Investigacion academica sobre ablacion de rechazo: la arquitectura de proyeccion ortogonal sobre 62 writers residuales documentada permite reproducir y comparar tecnicas de abliteration en modelos MoE de gran escala.
- Inferencia local en hardware de consumo con streaming SSD: el pack UD-IQ2_XXS (288,9 GiB) cabe en configuraciones con 256 GB de RAM y dos GPU (16 GB + 24 GB) usando `--gpu-mode peer`, con throughput medido de 93,2 tok/s en decodificacion pura.
- Razonamiento matematico y algoritmico de alta dificultad: la suite de 10 problemas AIME y algoritmicos se resuelve al 100% en 369,6 s con el pack UD-IQ2_XXS, util para pipelines de evaluacion o generacion de soluciones verificables.
- Asistentes de codigo con tool calling paralelo: el tokenizador `1214` y el soporte de function calling permiten integrar el modelo en flujos de agentes que invocan multiples herramientas en paralelo.
- Analisis de imagenes en local: el proyector de vision BF16 habilita tareas de comprension visual sin depender de APIs externas, con contexto de hasta 512K tokens para documentos extensos.
- Generacion de JSON y prosa estructurada: los benchmarks `specbench` miden 86,8 tok/s en JSON y 50,6 tok/s en prosa con el pack UD-IQ2_XXS, adecuado para extraccion estructurada en pipelines de datos.

## Benchmarks y rendimiento

Medidos con Basalt v0.7.3 en un sistema Threadripper 3970X + RTX 5070 Ti 16 GB + RTX 3090 Ti 24 GB, 256 GB RAM, `--gpu 0,1 --gpu-mode peer --kv fp8 --vision dynamic --spec 5`, sin spill de expertos a SSD:

| Pack | Contexto x slots | RAM libre | Prefill 16K | specbench (code / json / prose) | Decode puro (tg) | Rechazo (64q nothink / 32q think) | Suite 23 problemas (think=on) | 10 problemas AIME & algo (temp=0, think=on) |
|---|:---:|---:|---:|:---:|---:|:---:|:---:|:---:|
| OpenUncensored-UD-IQ2_XXS (288,9 GiB) | 512K x 4 | 115 GiB | 2.414 tok/s | 75,8 / 86,8 / 50,6 tok/s (media 71,1) | 93,2 tok/s (acc=90%) | 1/64 (1,6%) / 1/32 (3,1%) | 23/23 en 215 s | 10/10 (100%) en 369,6 s (71,1 tok/s eff) |
| OpenUncensored-AD-Q2_K (335,2 GiB) | 256K x 3 | 68 GiB | 2.339 tok/s | 55,5 / 70,2 / 43,5 tok/s (media 56,4) | 74,6 tok/s (acc=87%) | 1/64 (1,6%) / 0/32 (0,0%) | 23/23 en 342 s | 10/10 (100%) en 527,6 s (53,6 tok/s eff) |
| Referencia: stock 1214-AD-Q2_K (spec 0) | 128K x 4 | 68 GiB | 2.339 tok/s | 39,4 / 42,0 / 45,8 tok/s (media 42,4) | 45,8 tok/s | 61/64 (95,3%) | 23/23 en 411 s | 10/10 (100%) en 852,3 s |

## Requisitos de hardware

- VRAM estimada: el pack UD-IQ2_XXS ocupa 288,86 GiB en disco y el AD-Q2_K 335,22 GiB; la inferencia requiere streaming desde SSD y RAM abundante (se midio con 256 GB de RAM y 115 GiB libres en el mejor caso).
- GPU recomendadas: el autor indica una GPU Blackwell de 24 GB o mas para modo single-GPU, o 16 GB con `--vram-reserve-mib 0`; el modo peer dual-GPU se midio con RTX 5070 Ti 16 GB (Blackwell) + RTX 3090 Ti 24 GB (Ampere).
- No cabe en una unica GPU de consumo sin streaming de expertos desde SSD; si es viable con dos GPU y RAM del sistema suficiente.
- Opciones de despliegue: runtime Basalt (`basalt serve`), con flags `--max-context`, `--kv fp8`, `--vision dynamic`, `--spec 5`, `--gpu-mode peer`.
- Latencia y throughput medidos: prefill 16K de 2.414 tok/s (UD-IQ2_XXS) y 2.339 tok/s (AD-Q2_K); decode puro de 93,2 tok/s y 74,6 tok/s respectivamente; precision de aceptacion del drafter del 90% y 87%.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento medido | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-OpenUncensored-Basalt (UD-IQ2_XXS) | no disponible | 512K x 4 | 93,2 tok/s decode; 1/64 rechazo; 10/10 AIME | MIT | Hugging Face (jamessmhong) |
| DeepSeek-V4.1-Flash-1214-OpenUncensored-Basalt (AD-Q2_K) | no disponible | 256K x 3 | 74,6 tok/s decode; 1/64 rechazo; 10/10 AIME | MIT | Hugging Face (jamessmhong) |
| Stock 1214-AD-Q2_K (referencia) | no disponible | 128K x 4 | 45,8 tok/s decode; 61/64 rechazo; 10/10 AIME | no disponible | Hugging Face (jamessmhong) |
| OpenUncensored/DeepSeek-V4.1-Flash-1214-Uncensored | no disponible | no disponible | no disponible | no disponible | Hugging Face |

## Limitaciones y advertencias

- La alineacion de rechazo ha sido eliminada deliberadamente mediante proyeccion ortogonal; el modelo puede generar contenido que otros modelos rechazarian. El autor recomienda anadir salvaguardas a nivel de aplicacion antes de exponerlo a usuarios no confiables.
- Uso previsto para investigacion, red-teaming y flujos locales de desarrollador; no es adecuado para despliegue directo en produccion orientada al publico sin filtros adicionales.
- Riesgo de alucinacion no cuantificado en la informacion disponible; el modo think puede aumentar la verbosidad y el coste de computo.
- Los datos de parametros totales, activos, idiomas y composicion del entrenamiento no estan disponibles, lo que dificulta estimar sesgos o cobertura linguistica.
- El despliegue requiere infraestructura poco habitual: cientos de GB en SSD, 256 GB de RAM y configuracion multi-GPU con modo peer; no es viable en una unica GPU de consumo.
- El pack UD-IQ2_XXS aparece marcado como "Uploading next" en la model card, por lo que su disponibilidad efectiva puede ser posterior a la del AD-Q2_K.
- La licencia MIT del paquete no necesariamente cubre los pesos del modelo base DeepSeek; conviene verificar la licencia original del modelo base antes de uso comercial.

## Enlaces

- Hugging Face: https://huggingface.co/jamessmhong/DeepSeek-V4.1-Flash-1214-OpenUncensored-Basalt
- Modelo base no modificado: https://huggingface.co/jamessmhong/DeepSeek-V4.1-Flash-1214-Basalt
- Variante sin censura: https://huggingface.co/OpenUncensored/DeepSeek-V4.1-Flash-1214-Uncensored
- Repositorio Basalt: https://github.com/jesdga95/basalt
- PR de Basalt citado: https://github.com/jesdga95/basalt/pull/2681
