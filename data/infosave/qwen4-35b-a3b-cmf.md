# infosave/Qwen4-35B-A3B-cmf

## Resumen

Qwen4-35B-A3B-cmf es una versión cuantizada en formato CMF del modelo base Qwen/Qwen4-35B-A3B, una arquitectura de mezcla de expertos (MoE) de Qwen. El repositorio lo publica el usuario infosave y contiene el modelo de texto en tres ficheros CMF independientes, cada uno acompañado de su correspondiente fichero `.mtp.cmf` con la cabeza de borrador (draft head) para predicción multi-token. El formato CMF está pensado para `cortiq`, un motor de inferencia escrito en Rust, sin Python ni framework de aprendizaje automático, compatible con CUDA, Vulkan, DX12 y Metal.

El modelo base tiene 35.000 millones de parámetros totales con aproximadamente 3.000 millones activos por token, e incorpora una tabla de embeddings de n-gramas de 20,5 mil millones de parámetros. La versión publicada ofrece tres niveles de cuantización (`q2tp`, `q4tp` y `q8_2f`) que permiten desplegar el modelo desde tarjetas de 6 GB hasta servidores multi-GPU y Apple Silicon. El repositorio acumula 4.377 descargas y está bajo licencia Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), inspirada en la arquitectura Qwen4 |
| Parámetros totales | 35.000 millones (modelo base); el repositorio ocupa 116,7 GB |
| Parámetros activos | Aproximadamente 3.000 millones por token |
| Longitud de contexto | No disponible (se han medido prompts de hasta 27.200 tokens, pero no se especifica el límite oficial) |
| Tipos de cuantización | `q2tp`, `q4tp`, `q8_2f` (formato CMF); también existe una variante NVFP4 en repositorio separado |
| Idiomas soportados | Inglés (en), ruso (ru), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | CMF (fichero `.cmf` más fichero `.mtp.cmf` para la cabeza de borrador) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de mezcla de expertos derivada de la línea Qwen4. Además de los 35.000 millones de parámetros del transformer, el modelo base incluye una tabla de embeddings de n-gramas de 20,5 mil millones de parámetros y una cabeza de borrador (*draft head*) para predicción multi-token, que en este repositorio se empaqueta como un fichero `.mtp.cmf` separado. El repositorio CMF es una conversión cuantizada de `Qwen/Qwen4-35B-A3B`; no aporta información propia sobre datos de entrenamiento, número de tokens, composición del dataset ni métodos de alineamiento como RLHF o DPO, por lo que esos detalles deben consultarse en el repositorio del modelo base.

Técnicamente, los ficheros CMF permiten que la cabeza de borrador cargue tres tokens por paso en decodificación voraz, lo que se traduce en aceleración de la decodificación cuando se usa junto con el motor `cortiq`. La plantilla de chat del modelo base define cuatro niveles de razonamiento (`xhigh`, `high` —por defecto—, `low` y `off`), seleccionables mediante flags del motor (`--no-think` para desactivarlo o `--reasoning-effort` para elegir otro nivel).

## Capacidades

- Generación de texto en inglés, ruso y chino.
- Razonamiento con niveles configurables: `xhigh`, `high`, `low` y `off`.
- Generación de código (Python, etc.) y respuesta a peticiones técnicas.
- Salida en formato JSON y conversación multi-turno.
- Soporte de decodificación especulativa mediante la cabeza de borrador (*draft head*), que acelera la generación voraz.
- Servidor HTTP compatible con la API de OpenAI (`cortiq serve`), con endpoint `/v1/chat/completions` y streaming.
- Compatibilidad multiplataforma: CUDA, Vulkan, DX12 y Metal (a través de wgpu).
- No se documentan en la model card capacidades de visión, audio o tool calling específicas; la card menciona un requisito de versión del motor para "pictures" pero no describe la funcionalidad.

## Casos de uso

- **Generación de código asistida**: con aproximadamente 3.000 millones de parámetros activos y una decodificación de 80–119 tok/s en una L4 con `q2tp`, el modelo es adecuado para autocompletar y generar funciones en editores o pipelines de revisión, usando `--no-think` para respuestas directas.
- **Servidor de chat compatible con OpenAI**: el comando `cortiq serve` expone el modelo tras una API HTTP OpenAI-compatible, lo que permite sustituir llamadas a modelos en la nube por inferencia local en entornos con GPU (L4, RTX 4090, PRO 6000, V100, etc.).
- **Despliegue de bajo consumo**: la variante `q2tp` cabe en tarjetas de 6 GB y 8 GB con velocidades de 30–104 tok/s, lo que permite ejecutar el modelo en estaciones de trabajo modestas o portátiles con Apple Silicon (8–10 tok/s en MacBook Air M4).
- **Atención a clientes multilingüe**: el modelo cubre inglés, ruso y chino, y admite conversación multi-turno con prompts de hasta 27.200 tokens en configuraciones de 2× V100 (`q8_2f`), útil para asistentes que mantienen historial largo.
- **Procesado de documentos largos**: con prompts de contexto extenso (16.000–27.000 tokens), el modelo permite resumir o consultar documentos largos en entornos con GPU suficientes (PRO 6000, múltiples V100).
- **Inferencia en dispositivos móviles**: la cuantización `q2tp` (26 GB) se ha medido a 2,9 tok/s en iPhone 16 y 2 tok/s en Snapdragon 778G, lo que la hace viable para aplicaciones de demostración o prototipado en móviles.
- **Integración en pipelines sin dependencias Python**: al ejecutarse con `cortiq` (Rust) sin framework de ML, encaja en entornos donde no se desea mantener una pila de Python/PyTorch.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.). Sin embargo, sí aporta mediciones de rendimiento y precisión de inferencia en distintas configuraciones:

| Plataforma / cuantización | Decodificación (tok/s) | Lectura de prompt | Memoria GPU | Notas |
|---|---|---|---|---|
| CUDA, NVIDIA L4 (24 GB), `q2tp` | 80–119 | 5.288 tokens en 2,6 s | 15,6 GB | `cortiq 0.9.75+` |
| CUDA, NVIDIA L4, `q4tp` | 80–112 | — | — | — |
| CUDA, 2× RTX 4090, `q4tp` | 198 / 391 / 529 (1, 2, 4 peticiones) | 3.393 tokens/petición | — | `cortiq 0.9.80`, DFlash 2 |
| CUDA, RTX PRO 6000 (96 GB), `q4tp` | 285–717 (DFlash 2) / 301–458 (head) | 17.100 tok/s en prompt de 16.700 tokens | — | `cortiq 0.9.74+` |
| CUDA, RTX 3060 (12 GB), `q4tp` | 79–152 | 1.973 tok/s en prompt de 7.349 tokens | — | Mitad de expertos en RAM |
| CUDA, 4× Tesla V100 32 GB, `q8_2f` | 141–176 (head) / hasta 270 (DFlash 2) | 5.700–5.800 tok/s en 16K | — | — |
| CUDA, 2× Tesla V100, `q8_2f` | 190 (temp 0,7) | 27.200 tokens en 6,1 s | — | 145 tok/s en 2×16 GB |
| Vulkan, NVIDIA L4, `q2tp` | 61–84 | 5.288 tokens en 7,5 s | — | — |
| MacBook Air M4 (24 GB), `q2tp` | 8–10 | — | — | Metal/wgpu, sin ventilador |
| iPhone 16, `q2tp` | 2,9 | — | — | Ficheros de 26 GB |
| Snapdragon 778G (8 GB RAM), `q2tp` | 2 | — | — | — |
| Tarjetas pequeñas (6/8/12 GB), `q2tp` CUDA | 104 (12 GB) / 73 (8 GB) / 34 (6 GB) | — | — | Expertos fuera en RAM |

Precisión frente a un forward en PyTorch f32 sobre los pesos originales bf16: KL medio de 0,04–0,06 para `q8_2f`, 0,09–0,13 para `q4tp` y 0,43–0,74 para `q2tp`, con resultados idénticos en CUDA, Vulkan y Metal.

## Requisitos de hardware

- **VRAM estimada**: `q2tp` ocupa 15,6 GB en la L4 según la medición del autor; `q4tp` se ha ejecutado en tarjetas de 12 GB (RTX 3060) repartiendo parte de los expertos en RAM del sistema. El repositorio completo ocupa 116,7 GB, aunque cada fichero de cuantización se descarga de forma independiente.
- **GPU recomendadas**: NVIDIA L4, RTX PRO 6000 Blackwell (96 GB), 2× RTX 4090 (24 GB cada una), 4× Tesla V100 32 GB, 2× Tesla V100 16 GB, RTX 3060 (12 GB).
- **GPU de consumo**: sí cabe en RTX 3060 (12 GB) con `q4tp` y en tarjetas de 6–8 GB con `q2tp` a velocidades reducidas; en Apple Silicon funciona en MacBook Air M4 (24 GB) a 8–10 tok/s.
- **Opciones de despliegue**: `cortiq-cli` (Rust) con backend CUDA, Vulkan, DX12 o Metal; servidor `cortiq serve` compatible con OpenAI. No se indican integraciones con vLLM, llama.cpp, Ollama o TGI.
- **Latencia y throughput**: ver tabla de benchmarks; el mejor caso medido es 717 tok/s en RTX PRO 6000 con DFlash 2 y 529 tok/s agregados en 2× RTX 4090 para cuatro peticiones simultáneas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Decodificación medida | Licencia | Formato / motor |
|---|---|---|---|---|---|
| **Qwen4-35B-A3B-cmf** (infosave) | 35B totales / ~3B activos | No disponible | 80–119 tok/s en L4 (`q2tp`); 285–717 en PRO 6000 | Apache 2.0 | CMF / `cortiq` |
| Qwen3.6-35B-A3B `q4tp` (mencionado en la card) | ~35B (MoE) | No disponible | 72–88 tok/s en L4 | No disponible | CMF / `cortiq` |
| Qwen4-35B-A3B base (bf16) | 35B totales / ~3B activos | No disponible | No disponible | Apache 2.0 (heredada) | safetensors / PyTorch |

La única comparación de rendimiento directa que ofrece el autor es contra Qwen3.6-35B-A3B en la misma L4: el `q4tp` de Qwen4-35B-A3B rinde a 80–112 tok/s frente a 72–88 tok/s del de Qwen3.6, y ocupa 15,6 GB frente a 19,0 GB. La versión NVFP4 del mismo modelo base (repositorio separado) alcanza 600 tok/s en RTX PRO 6000 con `cortiq 0.9.74`. No hay datos de benchmarks de calidad (MMLU, HumanEval, etc.) para ninguno de los modelos comparados en la información disponible.

## Limitaciones y advertencias

- **Sin benchmarks de calidad**: no se publican métricas de MMLU, HumanEval, GSM8K ni similares; la única validación numérica es la divergencia KL frente al forward en f32 del modelo base.
- **Divergencia de cuantización**: `q2tp` tiene un KL medio de 0,43–0,74 frente a 0,04–0,06 de `q8_2f`, por lo que las respuestas con `q2tp` pueden desviarse apreciablemente del modelo original.
- **Idiomas**: solo se documentan inglés, ruso y chino; no hay información sobre castellano ni otros idiomas.
- **Contexto**: no se especifica oficialmente la longitud máxima de contexto; las mediciones de prompts de hasta 27.200 tokens no garantizan que sea el límite del modelo.
- **Dependencia de `cortiq`**: el formato CMF solo es utilizable con el motor `cortiq`, cuyas versiones mínimas varían según la GPU (0.9.29, 0.9.74, 0.9.75, 0.9.80 según el caso).
- **Reparto en RAM del sistema**: en tarjetas pequeñas, los expertos que no caben en VRAM se ejecutan desde la memoria del sistema, con caídas de rendimiento (34 tok/s en 6 GB frente a 104 tok/s en 12 GB).
- **Cabeza de borrador opcional**: el `.mtp.cmf` debe colocarse junto al fichero principal para activar la decodificación especulativa; sin él se pierde esa aceleración.
- **Licencia Apache 2.0**: permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen/Qwen4-35B-A3B, ya que este repositorio es una conversión cuantizada.
- **Niveles de razonamiento**: el comportamiento por defecto (`high`) activa razonamiento; en producción puede ser necesario fijar `--no-think` o `--reasoning-effort` para controlar latencia y formato de salida.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/infosave/Qwen4-35B-A3B-cmf
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante NVFP4 para Blackwell: https://huggingface.co/infosave/Qwen4-35B-A3B-Blackwell-cmf
- Repositorio del formato CMF: https://github.com/infosave2007/cmf
- Perfil del autor en Hugging Face: https://huggingface.co/infosave
- Crate `cortiq-core` en crates.io: https://crates.io/crates/cortiq-core
