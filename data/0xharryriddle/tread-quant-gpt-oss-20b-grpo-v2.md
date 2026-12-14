# 0xharryriddle/tread-quant-gpt-oss-20b-grpo-v2

## Resumen

Tread-Quant (`gpt-oss-20b`) es un ajuste fino de `openai/gpt-oss-20b` desarrollado por `@0xharryriddle` para la White Circle Halo Competition 2026. El modelo se entrena mediante GRPO online puro (sin SFT ni datos de profesor) dentro de un entorno de investigación cuantitativa con un oráculo contrafactual que devuelve una recompensa binaria 0/1 por episodio. El objetivo es estudiar el efecto del RL con recompensa binaria sobre la higiene de backtests en modelos abiertos pequeños.

El repositorio contiene un checkpoint BF16 fusionado en la raíz y dos adaptadores LoRA (r=32, α=64) bajo `adapters/h1b-ckpt12/` y `adapters/h1b-wc/`. El modelo base es un MoE disperso de 20B parámetros con ventana de contexto larga; el ajuste se realizó sobre GPUs H200 con atención `eager`, LR 1e-05, schedule coseno y 4 grupos × 8 generaciones por paso. La relevancia actual radica en su metodología: RL puramente ambiental con oráculo determinista para evaluar causalidad point-in-time y contabilidad en tareas de datos de mercado sintéticos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE disperso (base `openai/gpt-oss-20b`) con adaptador LoRA r=32, α=64 |
| Parametros totales | 20B (modelo base; recuento del repo sin verificar) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (checkpoint fusionado); MXFP4 (base de referencia) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (pesos y adaptador); código Halo bajo Halo License (`LICENSE-HALO.md`) |
| Formato de pesos | safetensors (checkpoint BF16 fusionado + LoRA en `adapters/`) |

## Arquitectura y entrenamiento

El modelo parte de `openai/gpt-oss-20b`, un transformer MoE disperso convertido a BF16 (T65) con plantilla de chat Harmony. El ajuste emplea GRPO online ambiental dentro del toolkit Halo: un servidor vLLM muestrea episodios de la política actual contra el entorno Tread-Quant, y un oráculo contrafactual ejecuta cada script dos veces (con filas futuras perturbadas tras el corte causal) devolviendo recompensa binaria 1/0. El adaptador LoRA (r=32, α=64) usa replay exacto de rutas de expertos y se entrena en sandboxes aislados Modal gVisor.

La ejecución H1b cubre 4 familias (`holdout-selection`, `no-edge`, `return-algebra`, `survivorship`) con 320 filas de prompt. Hiperparámetros: LR 1e-05, schedule coseno con 3 pasos de warmup, KL β=0, 4 grupos × 8 generaciones por paso, atención `eager`, GPUs H200. El candidato publicado es el paso 12 de 25 planificados, fusionado a BF16 (recipe sha256 `7f64724d…`). No hubo SFT ni código de profesor.

## Capacidades

- Generación de código Python (`solution.py`) para tareas de datos de mercado sintéticos dentro de sandboxes aislados.
- Razonamiento multi-paso con ejecución de herramientas y verificación de causalidad point-in-time.
- Detección de fugas de información (look-ahead) en scripts de backtesting mediante el oráculo contrafactual.
- Cumplimiento de integridad contable en cálculos de retornos, splits, dividendos y supervivencia.
- Soporte de tool calling implícito en el bucle de entorno (ejecución de scripts y sondas de inspección).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo de razonamiento con etiquetas think heredado de la plantilla Harmony del modelo base.

## Casos de uso

- Investigación de RL con recompensa binaria: el modelo sirve para estudiar cómo GRPO online con oráculo determinista modifica hábitos de backtest en modelos pequeños; su entrenamiento sin SFT permite aislar el efecto del RL puro.
- Auditoría de backtests financieros: el modelo puede escribir y ejecutar scripts que respeten causalidad point-in-time, verificados por el oráculo contrafactual con cero falsos negativos.
- Evaluación de higiene de datos en pipelines cuantitativos: útil para generar sondas que detecten look-ahead y errores contables en datasets de mercado sintéticos.
- Experimentos de reproducibilidad en competiciones: el repositorio incluye recetas con sha256 y conjuntos de evaluación pre-registrados (`fresh`, 90 ítems × 3 semillas).
- Análisis de trampas corporativas (splits, dividendos): el modelo pasa 8/8 sondas en el caso `corporate-actions` (`tq-629037a8a881b330`) y reconoce precios pre-ajustados en su gemelo limpio.
- Validación cruzada purgada: pasa 6/6 sondas en el caso `purged-cross-validation` (`tq-04ee4449892db5a0`) donde las tres líneas base fallan.
- Estudio de generalización fuera de familia: el split `fresh` (tres familias no vistas en entrenamiento) permite medir transferencia real del RL.

## Benchmarks y rendimiento

Evaluación en el cohorte `fresh` (90 ítems × 3 semillas, 3 familias no vistas en entrenamiento; 3.672 episodios agrupados, 0 inválidos de infraestructura):

| Modelo | Aciertos | Tasa |
|---|---|---|
| Tread-Quant v2 | 60/270 | 22,2 % |
| Base MXFP4 crudo | 39/270 | 14,4 % |
| Base BF16 | 31/270 | 11,5 % |
| Base con prompting | 23/270 | 8,5 % |

Contrastes pareados (intervalo estratificado por clúster percentil): v2 − crudo +7,78 pp [+2,96, +12,59] (40 victorias, 19 derrotas); v2 − BF16 +10,74 pp [+6,30, +15,56] (41 victorias, 12 derrotas); v2 − prompting +13,70 pp [+7,78, +19,63] (52 victorias, 15 derrotas). Decisión primaria `superior`, veredicto de retención `pass`.

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada; el repo ocupa 43,6 GB (checkpoint BF16 + adaptadores).
- GPU de entrenamiento: H200 (según la model card).
- GPU recomendadas para inferencia: no disponible; por tamaño del base (20B MoE) se requiere hardware de datacenter o cuantización agresiva, pero el dato no está confirmado en la información.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: `transformers` (librería declarada); el entrenamiento usó servidor vLLM. Otras opciones no confirmadas.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en `fresh` | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tread-Quant v2 | 20B (base) + LoRA r=32 | no disponible | 22,2 % (60/270) | Apache 2.0 (Halo License para código) | Hugging Face |
| `openai/gpt-oss-20b` BF16 | 20B | no disponible | 11,5 % (31/270) | Apache 2.0 | Hugging Face |
| `openai/gpt-oss-20b` MXFP4 | 20B | no disponible | 14,4 % (39/270) | Apache 2.0 | Hugging Face |
| `openai/gpt-oss-20b` con prompting | 20B | no disponible | 8,5 % (23/270) | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- Uso previsto exclusivamente de investigación: no debe emplearse para trading, asesoramiento financiero ni otros arneses.
- Los números de familias entrenadas no deben interpretarse como generalización; la evaluación válida es la fila `fresh` con su intervalo.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no cuantificado en la información; el modelo se evalúa con oráculo determinista, no con métricas de texto libre.
- Limitaciones de contexto e idioma: no disponibles.
- Restricción de licencia: los pesos y el adaptador son Apache 2.0, pero el código Halo está bajo Halo License (`LICENSE-HALO.md`), lo que puede afectar a la redistribución del pipeline de entrenamiento.
- El checkpoint publicado es el paso 12 de 25 planificados; no es el modelo final de la ejecución completa.
- El recuento de parámetros del repo está sin verificar y no debe usarse para inferir VRAM.
- La competición (White Circle Halo 2026) condiciona el contexto de evaluación; los resultados pueden no ser comparables con benchmarks estándar.

## Enlaces

- Hugging Face: https://huggingface.co/0xharryriddle/tread-quant-gpt-oss-20b-grpo-v2
- Space interactivo y visor de trazas: https://huggingface.co/spaces/0xharryriddle/tread-quant-ft-gpt-oss
- Repositorio Halo: https://github.com/whitecircle/halo
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
