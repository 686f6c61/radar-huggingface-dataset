# metafloor-ai/manifest-finance-4b-v0.7

## Resumen

manifest-finance-4b-v0.7 es un adaptador LoRA (PEFT) publicado por metafloor-ai sobre el modelo base Qwen/Qwen3.5-4B. Su proposito es actuar como analista de finanzas de cadena de suministro: responde preguntas de direccion (C-suite) sobre un trimestre concreto de una empresa, vinculando las operaciones de supply chain con los resultados financieros. La salida sigue una estructura fija: veredicto y cifra clave primero, despues las razones con sus numeros, la accion con responsable y plazo, y los puntos a vigilar.

El adaptador ocupa 122 MB (repositorio de 0,1 GB) y se entrena con LoRA de rango 16 sobre las proyecciones de atencion, atencion lineal y MLP del modelo base, en dos etapas de SFT que suman 1,6 GPU-horas. Segun la model card, en 300 tareas financieras retenidas (FIN-300) obtiene 89,4 sobre 100 frente a 23,8 del Qwen3.5-4B base (3,8x), y supera en 54,9 puntos a la version anterior Manifest v0.6 4B.

Es relevante porque muestra un caso de especializacion vertical muy barata (menos de dos horas de GPU) que convierte un modelo generalista de 4B en un asistente financiero con formato de salida verificable por codigo (`name: value`), evaluado con un conjunto congelado por hash y sin solapamiento con entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre Qwen/Qwen3.5-4B; transformer con atencion lineal (kernels flash-linear-attention) y MLP |
| Parametros totales | No disponible para el adaptador; el modelo base es de 4B (no se detalla el desglose) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible explicitamente; en evaluacion se usan presupuestos de 1.536 tokens de generacion (base 2.048, ampliable a 4.096) |
| Tipos de cuantizacion | No disponible (entrenado en bf16; el adaptador se carga sobre el base en bf16) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA, 122 MB) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 16, alpha 16 y dropout 0,05 aplicado sobre Qwen3.5-4B. Las matrices adaptadas cubren q_proj, k_proj, v_proj y o_proj en atencion; in_proj_qkv, in_proj_z y out_proj en la atencion lineal; y gate_proj, up_proj y down_proj en el MLP. El entrenamiento se hizo con transformers 5.5.0, peft 0.20.0 y kernels de flash-linear-attention en bf16, en una unica GPU alquilada de 24 GB o mas.

El SFT consta de dos etapas sobre 4.765 registros financieros (mas 106 de desarrollo), cada uno con una pregunta C-suite sobre un trimestre de empresa y una respuesta con razonamiento verificado y modo thinking activado. La etapa 1 (2 epocas, 4,6M tokens por epoca, LR 2e-4, 382 pasos, 0,96 h) parte del base; la etapa 2 (1 epoca, 5,8M tokens, LR 1e-4, 251 pasos, 0,61 h) reutiliza los mismos registros con la forma de prompt del test, terminando en un bloque `name: value` y calculando la perdida sobre toda la respuesta. La perdida de entrenamiento final es 0,461 y la de desarrollo 0,479. No se menciona RLHF ni DPO.

## Capacidades

- Generacion de texto con razonamiento explicito en modo thinking (etiquetas think) antes de la respuesta final.
- Analisis financiero de cadena de suministro: vincula metricas operativas con resultados financieros de un trimestre de empresa.
- Estructura de respuesta fija: veredicto y cifra clave, razones con numeros, accion con responsable y plazo, y elementos a vigilar.
- Salida legible por maquina: cierra con una linea `name: value` por cada output solicitado (nombre, unidad y significado), lo que permite validacion automatica.
- Cumplimiento de formato: segun la model card, completa todas las lineas `name: value` solicitadas en el 100% de las 300 tareas (el base fallo en 10 de 300).
- Conversacional de un turno con contexto de empresa primero y pregunta despues; no se documentan tool calling, function calling ni capacidades de agente multi-paso.
- Solo ingles; sin vision ni audio.

## Casos de uso

- Informes trimestrales para direccion: se introduce el contexto de un trimestre (datos operativos y financieros) y una pregunta C-suite; el modelo devuelve veredicto, cifras y accion con responsable y plazo, listo para un comite de direccion.
- Monitorizacion de KPIs de supply chain en un pipeline: al pedir outputs con nombre y unidad, el bloque `name: value` se parsea y se carga en un cuadro de mando sin postprocesado manual.
- Analisis de desviaciones de coste logistico: el modelo relaciona variaciones operativas (inventario, plazos, transporte) con su impacto en margen y propone acciones con plazos concretos.
- Alertas de riesgo de proveedor: con los datos del trimestre, genera un veredicto y los indicadores a vigilar, util como borrador para equipos de compras.
- Formacion y simulacion: escenarios sinteticos de empresa-trimestre para entrenar analistas junior, aprovechando que el modelo explica el razonamiento antes de la respuesta.
- Validacion automatica de respuestas financieras: por su formato estricto y su evaluacion por codigo, sirve como generador de borradores en un flujo con revision humana y comprobacion de cifras contra el oraculo.
- Asistente interno de finanzas en ingles: despliegue sobre el Qwen3.5-4B base con el adaptador, para consultas acotadas a un trimestre y una empresa.

## Benchmarks y rendimiento

Resultados publicados en la model card (escala 0-100, decodificacion greedy):

| Test | Modelo base | Items | Base | Este modelo | Ganancia (IC 95%) | Relativa | Mejor / igual / peor que base |
|---|---|---|---|---|---|---|---|
| Finance tasks (FIN-300) | Qwen3.5-4B | 300 | 23,8 | 89,4 | +65,6 (+62,3 a +69,0) | 3,8x | 96% / 3% / 1% |
| FIN-300, base con segundo turno para listar cifras | Qwen3.5-4B | 300 | 24,1 | 89,4 | +65,4 (+62,0 a +68,8) | 3,7x | 96% / 3% / 1% |
| FIN-300 | Manifest v0.6 4B (manifest-orchestrator-4b) | 300 | 34,5 | 89,4 | +54,9 (+50,5 a +59,5) | no indicada | 82% / 13% / 5% |

Detalles de evaluacion: el base se ejecuta con thinking desactivado (su mejor ajuste en esta prueba: 23,8 con thinking off frente a 9,5 con thinking on); este modelo con thinking activado. La correccion es por codigo: cada numero exigido debe caer dentro de la tolerancia de un oraculo y coincidir la etiqueta del veredicto; el bloque de razonamiento se descarta antes de corregir. Los conjuntos se congelaron con manifiesto hash y se comprobaron solapamientos con entrenamiento por similitud de 13-gramas y de embeddings. No hay resultados de MMLU, HumanEval, GSM8K ni otros benchmarks generales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el adaptador pesa 122 MB, pero debe cargarse sobre Qwen3.5-4B en bf16; con 4B parametros el base ronda los 8 GB en bf16 (estimacion propia, no indicada en la model card).
- GPU recomendadas: el entrenamiento se hizo en una GPU alquilada de 24 GB o mas; para inferencia cabe en GPUs consumer de 24 GB (RTX 3090/4090) y en GPUs de datacenter (A100, H100) con holgura.
- Cabe en GPU consumer: si, previsiblemente en tarjetas de 12-24 GB segun cuantizacion del base (no se documentan cuantizaciones del adaptador).
- Despliegue: el ejemplo oficial usa transformers, peft y torch con device_map="auto"; el modelo base puede servirse con vLLM, TGI, llama.cpp u Ollama, pero el adaptador solo esta documentado para el flujo PEFT (no se confirma soporte en esos motores).
- Latencia y throughput: no disponibles. En evaluacion se usan hasta 1.536 tokens nuevos por respuesta (ampliable a 4.096).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en FIN-300 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| manifest-finance-4b-v0.7 | Adaptador LoRA sobre 4B | No disponible | 89,4 | Apache 2.0 | Hugging Face (peft, safetensors) |
| Qwen3.5-4B (base) | 4B | No disponible | 23,8 (thinking off) / 9,5 (thinking on) | No indicada en la ficha | Hugging Face |
| Manifest v0.6 4B (manifest-orchestrator-4b) | 4B (adaptador) | No disponible | 34,5 | No indicada en la ficha | Hugging Face |

No se dispone de datos de otros modelos comparables (p. ej. especializaciones financieras de 4B) en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado y evaluado solo con preguntas que incluyen los datos necesarios; la model card advierte que no se cubren preguntas con datos faltantes ni documentos financieros reales de empresas (la descripcion se corta en ese punto).
- Solo ingles; no hay soporte multilingue declarado.
- Riesgo de alucinacion en cifras: aunque la evaluacion es por codigo contra un oraculo, en produccion las respuestas deben verificarse contra la fuente de datos.
- La evaluacion se hizo con decodificacion greedy y thinking activado; desviarse de ese ajuste (thinking off, muestreo) puede degradar mucho el rendimiento, como muestra el base (23,8 frente a 9,5).
- Es un adaptador, no un modelo autonomo: requiere Qwen3.5-4B y la libreria peft; no hay pesos fusionados ni GGUF publicados.
- Repositorio muy reciente y con pocas descargas (4) y 0 likes; no hay validacion externa independiente de los resultados.
- Licencia Apache 2.0 permisiva para uso comercial, pero el modelo base tiene su propia licencia que debe revisarse.
- No se documentan capacidades de tool calling ni de agente; el uso previsto es de un turno con contexto y pregunta.

## Enlaces

- Hugging Face: https://huggingface.co/metafloor-ai/manifest-finance-4b-v0.7
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Version anterior citada: manifest-orchestrator-4b (sin URL directa en la informacion disponible)
