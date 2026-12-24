# anoane/DeepSeek-V4.1-Flash-1214-anemone-pp5

## Resumen

DeepSeek-V4.1-Flash-1214-anemone-pp5 es un repositorio de pesos del modelo DeepSeek-V4.1-Flash-1214 (desarrollado por DeepSeek AI) redistribuido por el usuario anoane en el formato propietario Anemone, concebido para ejecutar el modelo en un split de paralelismo por pipeline de cinco etapas (PP5) sobre GPU. No es un ajuste fino ni una variante nueva: contiene los pesos originales convertidos mediante `make_pack.py` y verificados con `make_pack.py verify`, junto con el recetario de instalación `anemone-pp5-1214-v0.0.14-beta.zip`.

La relevancia de esta ficha no reside en una innovación del modelo en sí, sino en la particularidad del empaquetado: 517.258.440.704 bytes repartidos en tres partes (`part1of3` a `part3of3`) y 48.504 tensores que incluyen matrices de expertos en FP4 (E2M1), matrices en FP8 (E4M3), una torre de visión, un borrador DSpark y tablas de n-gramas de Engram (195,32 GiB). El repositorio está etiquetado como MoE, con una ventana de contexto de 1.048.576 tokens y licencia MIT.

Es un artefacto de despliegue de nicho: el valor de esta entrada para un lector técnico es entender la arquitectura subyacente del modelo base, los requisitos de hardware (cuatro GPU clase 80 más una RTX PRO 6000 Blackwell de 96 GB en el split PP5 de referencia) y los riesgos del recetario público incluido (claves de demo accesibles).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (transformer con mezcla de expertos); incluye torre de visión, borrador DSpark y tablas de n-gramas Engram |
| Parametros totales | no disponible (el repo indica 48.504 tensores y 517.258.440.704 bytes, sin desglose de parámetros) |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens (según el recetario y las configuraciones de cliente incluidas) |
| Tipos de cuantizacion | FP4 (E2M1) en expertos, FP8 (E4M3) en matrices; existe además un mapa FITQ híbrido de 3,0 bpw en otro repo |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | Anemone (`original.anemone`, empaquetado en tres partes); `tokenizer.bin` para el front-end |

## Arquitectura y entrenamiento

El modelo base es DeepSeek-V4.1-Flash-1214, una arquitectura MoE de DeepSeek AI. El paquete `original.anemone` preserva los pesos originales con precisión mixta: los expertos se almacenan en FP4 (E2M1) y las matrices en FP8 (E4M3), lo que reduce el espacio respecto a un checkpoint en bf16. Junto con los pesos del transformer, el paquete contiene una torre de visión (lo que habilita entrada de imágenes), un borrador "DSpark" (compatible con decodificación especulativa) y las tablas de n-gramas del componente Engram, que pesan 195,32 GiB y se consultan durante la inferencia.

No hay información sobre el número de tokens de entrenamiento, la composición del dataset ni la existencia de fases de RLHF/DPO o de refuerzo en el material proporcionado. Tampoco se documentan cambios arquitectónicos respecto al checkpoint original: la conversión a Anemone es una transformación de formato, no de arquitectura. El repo enlaza una evaluación "golden" sobre 435 casos y 66.272 posiciones (54.412 con probabilidad top-1 ≥ 0,90) que mide la fidelidad del paquete frente a las generaciones greedy del modelo original, no la calidad intrínseca del modelo.

## Capacidades

- Generación de texto en el pipeline `text-generation` con hasta 1.048.576 tokens de contexto.
- Entrada multimodal: el paquete incluye la torre de visión y el recetario indica que las imágenes funcionan en este split (en línea o descargadas).
- Razonamiento en modo explícito opcional: la CLI admite `--reasoning_effort=0`, lo que implica que existen niveles de esfuerzo de razonamiento.
- Decodificación especulativa mediante el borrador DSpark incluido en el pack.
- Acceso a memoria de n-gramas mediante Engram, con 195,32 GiB de tablas cargadas al arrancar (con opción de autotune para lecturas de filas cuando no caben en RAM).
- API compatible con OpenAI en `/v1`, con autenticación por bearer key y archivo de claves por usuario.
- Concurrencia configurable (`--concurrency=balanced`).
- No hay documentación sobre tool calling, agentes, capacidades multilingües concretas ni otros modos.

## Casos de uso

- Inferencia local de contexto ultra-largo: el modelo acepta hasta 1.048.576 tokens, lo que permite procesar libros completos, bases de código enteras o históricos de conversación extensos sin chunking en máquinas con el hardware adecuado.
- Investigación sobre decodificación especulativa: el borrador DSpark incluido permite experimentar con aceptación de tokens y medir impacto en throughput frente a generación autoregresiva pura.
- Evaluación de cuantización FP4/FP8 en MoE: el paquete permite reproducir el comportamiento del modelo original con expertos en FP4 y compararlo con la variante FITQ híbrida de 3,0 bpw publicada en otro repositorio del mismo autor.
- Procesamiento multimodal batch: la torre de visión incluida y la API compatible con OpenAI permiten integrar el modelo en pipelines de descripción de imágenes o análisis de documentos escaneados, siempre que el despliegue lo permita.
- Servicio interno con API compatible OpenAI: el recetario instala un servicio systemd con clave por usuario, pensado para un endpoint interno en loopback (`127.0.0.1:8321`) consumido por clientes como pi.dev o DeepSeek harness.
- Reproducción y auditoría de packs: el verificador `make_pack.py verify` y el digest de cabecera (`f81aecee94fad268`) hacen de este repo un caso de estudio para pipelines de empaquetado reproducible de checkpoints grandes.
- Benchmarking de fidelidad: el dataset golden de 435 casos permite calibrar si un despliegue concreto reproduce las salidas greedy del original, útil antes de mover el modelo a producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de calidad es la evaluación "golden" de fidelidad del paquete frente a las generaciones greedy del DeepSeek-V4.1-Flash-1214 original (435 casos, 66.272 posiciones, 54.412 con probabilidad top-1 ≥ 0,90), que mide paridad de salida del empaquetado y no capacidad del modelo.

## Requisitos de hardware

- Tamaño del paquete: 517.258.440.704 bytes (≈481,7 GiB); Anemone lo reporta como 195,32 GiB para las tablas Engram únicamente.
- Configuración de referencia del split PP5: 4 × NVIDIA clase 80 (en orden PCI, `CARD_ORDER=0,1,3,4,2` en la máquina de referencia) más 1 × NVIDIA RTX PRO 6000 Blackwell Workstation Edition de 96 GB a 400 W.
- RAM de host: las tablas Engram (195,32 GiB) se deben cargar en memoria si se quiere arranque completo; si no caben, se usa `anemone autotune --stage=engram` con ficheros de tokens reales.
- No cabe en GPUs de consumo convencionales (RTX 4090, 3090); el requisito mínimo documentado es el conjunto de varias tarjetas citado arriba.
- Opciones de despliegue: servidor Anemone v0.0.14-beta (`/opt/anemone/anemone serve --placement=pp5`), servicio systemd `anemone-pp5-1214`, o el split alternativo TP4_FITQ (cuatro tarjetas, con pérdida) usando los ficheros del repo `fitq-hybrid-3.0bpw`. No hay soporte documentado para llama.cpp, Ollama, vLLM ni TGI.
- Latencia y throughput: no disponibles; el recetario solo indica que la carga tarda "minutos" y que `journalctl -u anemone-pp5-1214 -b` muestra los tiempos de carga.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto | Pesos | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214 (original) | MoE, multimodal | 1.048.576 | BF16/FP8 (no detallado) | no disponible | Hugging Face `deepseek-ai/DeepSeek-V4.1-Flash-1214` |
| DeepSeek-V4.1-Flash-1214-fitq-hybrid-3.0bpw | Same base, cuantizado | 1.048.576 (heredado) | FITQ híbrido 3,0 bpw | no disponible | Hugging Face `anoane/DeepSeek-V4.1-Flash-1214-fitq-hybrid-3.0bpw` |
| Este repo (anemone-pp5) | Mismo base en formato Anemone | 1.048.576 | FP4 expertos + FP8 matrices, 517,3 GB | MIT | Hugging Face `anoane/DeepSeek-V4.1-Flash-1214-anemone-pp5` |

No hay comparativa con otros modelos de la categoría (mismo tamaño o misma tarea) en el material proporcionado. La diferencia entre los tres artefactos es de empaquetado y cuantización, no de arquitectura.

## Limitaciones y advertencias

- El repositorio tiene 0 descargas y 0 likes y es un artefacto de redistribución de un tercero, no una publicación oficial de DeepSeek AI.
- El recetario incluye claves de demo públicas (`demo-pi`, `demo-dsh`, `demo-alice`, `demo-bob`) en `keys/anemone-users.demo.keys`. Cualquiera con el zip puede usarlas; el README avisa de que deben reemplazarse antes de exponer el endpoint fuera de loopback.
- El modo de instalación por defecto expone la API en `127.0.0.1:8321`; abrirla a red exige revisar autenticación, firewall y rotación de claves.
- Dependencia de hardware poco común (cuatro GPU clase 80 más una RTX PRO 6000 Blackwell) y de un runtime propietario, Anemone, en versión beta (v0.0.14-beta).
- La cuantización FP4 en expertos introduce pérdida no cuantificada en el material disponible; solo la comparativa golden de fidelidad sirve como control.
- Riesgo de alucinación, sesgos y degradación de idioma propios de DeepSeek-V4.1-Flash-1214: no disponibles en la información proporcionada y no medidos en este paquete.
- Los idiomas soportados no están documentados, pese a que el pipeline es `text-generation` y el modelo puede responder en varios; no hay garantía explícita.
- Aunque la licencia del repo es MIT, el modelo base tiene su propia licencia (no indicada en esta ficha); verificar derechos de uso comercial directamente en el repo de DeepSeek AI antes de producción.
- El tamaño real del paquete (≈481,7 GiB) supera la cuota por fichero del Hub (500 GB), por lo que el artefacto está dividido en tres partes que deben unirse en orden; un ensamblado incorrecto rompe la verificación de SHA-256 (`8271b79e9172902884c02d769ee416b8bb0b47e020527bce5e8f2d04560a2524`).

## Enlaces

- Repositorio del modelo: https://huggingface.co/anoane/DeepSeek-V4.1-Flash-1214-anemone-pp5
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214 (revisión `8108c1f477ea07125394e8be834696f6f9b13cfe`)
- Variante FITQ híbrida: https://huggingface.co/anoane/DeepSeek-V4.1-Flash-1214-fitq-hybrid-3.0bpw
- Dataset golden de evaluación: https://huggingface.co/datasets/anoane/anemone-ds41f1214-golden
- Runtime Anemone: https://github.com/anoane/anemone
- Recetario de instalación: `anemone-pp5-1214-v0.0.14-beta.zip` (adjunto al repositorio)
