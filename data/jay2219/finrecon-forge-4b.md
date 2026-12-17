# jay2219/FinRecon-Forge-4B

## Resumen

FinRecon-Forge-4B es un adaptador LoRA (PEFT) sobre el modelo base Qwen/Qwen3.5-4B, desarrollado por el usuario jay2219, especializado en la reconciliación de cifras financieras en documentos regulatorios indios (NSE, RBI y SEBI). El adaptador resuelve un problema concreto de verificación documental: no solo responde preguntas sobre cifras financieras, sino que exige que cada respuesta incluya un registro JSON con citas textuales, unidades normalizadas, una fórmula y un resultado que un verificador determinista en Python puede re-comprobar. El modelo está entrenado para rechazar explícitamente la respuesta cuando el documento no divulga un dato.

El adaptador ocupa 0,4 GB en el repositorio, lo que corresponde a los pesos LoRA en safetensors sobre un modelo base de 4.000 millones de parámetros. El entrenamiento se realizó con SFT y LoRA (rango 64, alpha 128) sobre la plataforma Adaption AutoScientist, con 1.942 filas de dominio construidas a partir de 30 documentos regulatorios publicados antes del 1 de octubre de 2026, más datos de replay de dominio general. La versión publicada corresponde a la ronda 1 (40 % de datos de replay); la ronda 2 reside en la rama `main` del repositorio `jay2219/adaption_indian_financial_reconciliat`.

La relevancia actual radica en su enfoque verificable: el modelo se evalúa con un examen congelado de 300 preguntas de documentos posteriores al 1 de octubre de 2026, nunca usadas en entrenamiento, y reporta tanto precisión de respuesta (82 % en dev, 90-94 % en conjuntos congelados) como porcentaje de salidas "totalmente verificadas" (78 % en dev). Es un caso de estudio de adaptación de dominio con verificación determinista y abstención obligatoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Qwen3.5 (adaptador de bajo rango) |
| Parametros totales | 4B (modelo base Qwen/Qwen3.5-4B); adaptador LoRA de 0,4 GB |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (nota: el README menciona `prefill_chunk_size=2048` para prompts > ~7.000 tokens en GPU de 16 GB) |
| Tipos de cuantizacion | no disponible (pesos del adaptador en safetensors, sin cuantizaciones publicadas) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador LoRA PEFT); requiere cargar el base Qwen3.5-4B |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen/Qwen3.5-4B, un transformer multimodal (el README indica que debe cargarse con `AutoModelForImageTextToText`, nunca con `AutoModelForCausalLM`). El adaptador LoRA tiene rango 64, alpha 128, dropout 0,1, tasa de aprendizaje 2e-4, 2 épocas con schedule coseno, y ataca las proyecciones `q, k, v, o, gate, up, down`.

Los datos de dominio son 1.942 filas construidas a partir de 30 filings y circulares publicados antes del 1 de octubre de 2026, adaptadas con "Improve Data Quality" de Adaption y filtradas por el verificador: 1.270 reescrituras aceptadas y 672 reemplazadas por filas verificadas, todas las 1.942 pasando el checker. Antes del entrenamiento se corrigieron 26 preguntas regulatorias cuyo significado estaba invertido y se rechazaron 335 reescrituras que eliminaban el valor calculado. AutoScientist reporta 2.837 filas de entrenamiento totales, incluyendo datos de replay de dominio general mezclados con las filas de dominio. No se menciona RLHF ni DPO; el entrenamiento es SFT con LoRA.

La innovación técnica principal es la verificación determinista: cada salida incluye un bloque JSON con `answer_status` (answered / unanswerable / partially_answerable), `scope_verified`, `extracted_values`, `reconciliation` y `abstention_reason`, y un verificador en Python comprueba que las cifras citadas provienen del documento y que la aritmética es correcta.

## Capacidades

- Generación de texto con formato estructurado: produce una auditoría en Markdown ("### Financial Reconciliation Audit" con secciones Scope Verified, Source & Citation, Verbatim Evidence, Unit Normalization, Reconciliation Math y Conclusion) más un bloque JSON.
- Reconciliación financiera con citas textuales: extrae valores, normaliza unidades y muestra la fórmula y el resultado.
- Abstención explícita: el modelo debe rechazar la respuesta cuando el documento no divulga una cifra (`answer_status: unanswerable`).
- Verificación determinista: la salida está diseñada para ser re-comprobada por un verificador en Python.
- Razonamiento multi-paso sobre tablas y secciones de un mismo documento (con debilidad conocida en reconciliación entre tablas: 52 % en dev).
- Capacidad multilingüe limitada: solo inglés declarado.
- No se documenta soporte de tool calling, function calling, agentes ni modo thinking en la información disponible.
- El modelo base Qwen3.5-4B es multimodal (carga con `AutoModelForImageTextToText`), pero el adaptador está entrenado y evaluado solo sobre texto extraído de documentos.

## Casos de uso

- Auditoría de estados financieros de empresas cotizadas en India: el modelo recibe un filing de NSE y devuelve una auditoría con citas textuales verbatim, unidades normalizadas y la fórmula de reconciliación, lo que permite a un analista revisar la evidencia sin abrir el PDF.
- Verificación automática de cifras en pipelines regulatorios: al emitir JSON con `extracted_values` y `reconciliation`, un verificador en Python puede comprobar en producción que cada número citado aparece literalmente en el documento y que la aritmética es correcta.
- Detección de datos no divulgados: en lugar de alucinar una cifra, el modelo devuelve `unanswerable` con `abstention_reason`, útil para sistemas que deben marcar campos ausentes en informes regulatorios.
- Extracción de métricas de circulares RBI y SEBI: el adaptador está entrenado con circulares, por lo que puede extraer y reconciliar cifras de normativa regulatoria india con la misma estructura de auditoría.
- Control de calidad en procesos de compliance interno: un equipo puede usar el modelo como primera pasada para reconciliar cifras entre estados consolidados y standalone, con la etiqueta de alcance (`scope_verified`) explícita.
- Evaluación de proveedores de datos financieros: el esquema JSON y el verificador permiten comparar extracciones de distintos sistemas contra el mismo documento fuente con una métrica objetiva ("fully verified").
- Prototipado de asistentes de análisis financiero con abstención: al exigir evidencia citada, el modelo es adecuado para demos donde el usuario necesita ver de dónde sale cada número antes de confiar en él.

## Benchmarks y rendimiento

Examen congelado de 300 preguntas de documentos publicados después del 1 de octubre de 2026, con hash previo al entrenamiento y nunca usadas en entrenamiento ni ajuste. Dev es un conjunto de 100 preguntas retenidas.

| Métrica | Base Qwen3.5-4B | FinRecon-Forge-4B |
|---|---|---|
| Answer accuracy, dev | 55 % | 82 % |
| Answer accuracy, frozen A (limpio) | 65 % | 90 % |
| Answer accuracy, frozen B (empresas desconocidas, trampas no respondibles) | 68 % | 94 % |
| Answer accuracy, frozen C (preguntas de A enterradas en páginas de relleno) | no reportado | 87 % |
| Fully verified, dev | 0 % | 78 % |
| Fully verified, frozen A / B / C | 0 % / 0 % / 0 % | 84 % / 51 % / 77 % |

Notas del autor: en frozen B, 39 de 44 preguntas standalone-versus-consolidated fallan solo en la etiqueta de alcance (la clave dice `not_applicable`, el modelo dice `consolidated` o `standalone`). Frozen C se ejecutó con filtro de densidad de páginas y A sin él, por lo que la comparación A vs C no es una prueba pura de ruido (84 % a 77 %, 9 pérdidas frente a 2 ganancias, McNemar p = 0,065). Áreas más débiles: reconciliación entre tablas (52 % en dev) y filings de energía, telecomunicaciones y FMCG (42 %). La ronda 2 (sin datos de replay) empata con la ronda 1 en dev (78 % cada una, p = 1,0) y no se ejecutó en el examen congelado.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base es de 4B parámetros; en fp16 requiere aproximadamente 8-9 GB de VRAM más overhead, y el README indica que con una GPU de 16 GB y prompts superiores a ~7.000 tokens es necesario usar `prefill_chunk_size=2048` para evitar OOM.
- GPU recomendadas: no se especifican modelos concretos; por tamaño, cabe en GPUs de consumo de 16 GB o más (por ejemplo, RTX 4080/4090) y en GPUs de datacenter como A100 o H100 con holgura.
- Cabe en GPU de consumo: sí, con al menos 16 GB de VRAM según la nota del README.
- Opciones de despliegue: el README muestra carga con `transformers` (`AutoModelForImageTextToText`) más `peft` (`PeftModel.from_pretrained`). No se documentan opciones de vLLM, llama.cpp, Ollama ni TGI para este adaptador.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FinRecon-Forge-4B (este) | 4B base + LoRA 0,4 GB | no disponible | 82 % accuracy en dev; 78 % fully verified en dev | apache-2.0 | Hugging Face, Kaggle, Space |
| Qwen/Qwen3.5-4B (base) | 4B | no disponible | 55 % accuracy en dev; 0 % fully verified | no disponible en la información | Hugging Face |
| jay2219/adaption_indian_financial_reconciliat (ronda 2) | 4B base + LoRA | no disponible | 78 % fully verified en dev (empata con ronda 1, p = 1,0) | no disponible en la información | Hugging Face (rama `main`) |
| Otros adaptadores financieros de 4B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se han identificado en la información proporcionada otros modelos comparables de la misma categoría (reconciliación financiera verificable sobre documentos regulatorios indios). La comparación principal es contra el modelo base Qwen3.5-4B, que obtiene 55 % de precisión en dev frente al 82 % del adaptador, y 0 % de salidas totalmente verificadas porque no sigue el formato de salida.

## Limitaciones y advertencias

- Evaluado solo sobre texto extraído de documentos NSE, RBI y SEBI de un único periodo; la generalización a otros mercados o periodos no está demostrada.
- El verificador prueba que las cifras citadas provienen del documento y que la aritmética es correcta, pero no puede probar que el modelo eligió la línea correcta del estado financiero.
- Áreas débiles conocidas: reconciliación entre tablas (52 % en dev) y filings de energía, telecomunicaciones y FMCG (42 %).
- En frozen B, 39 de 44 preguntas standalone-versus-consolidated fallan solo por la etiqueta de alcance; la puntuación estricta se reporta tal cual.
- La comparación frozen A vs C no es una prueba pura de ruido (filtro de densidad de páginas aplicado solo a C; McNemar p = 0,065).
- Los conjuntos de evaluación tienen 100 preguntas por split, por lo que los intervalos de confianza son amplios.
- Solo inglés declarado; no hay soporte multilingüe documentado.
- No usar para decisiones de inversión o compliance sin revisión humana (advertencia explícita del autor).
- Los filings y circulares pertenecen a sus editores; la licencia apache-2.0 cubre el adaptador, no los documentos fuente.
- La ronda 2 no se ejecutó en el examen congelado, por lo que no hay comparación directa en el conjunto más exigente.
- El adaptador requiere cargar el base Qwen3.5-4B con `AutoModelForImageTextToText`; usar `AutoModelForCausalLM` no funciona según el README.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jay2219/FinRecon-Forge-4B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Repositorio relacionado (ronda 2 en `main`): https://huggingface.co/jay2219/adaption_indian_financial_reconciliat
- Write-up interactivo (Space): https://huggingface.co/spaces/jay2219/finrecon-forge-4b
- Kaggle: https://www.kaggle.com/models/jay9122/finrecon-forge-4b
- Revisión citada del adaptador: `fb33e66b2f0871849fdfc87104ec9e178cf9a660`
