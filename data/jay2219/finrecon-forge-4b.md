# jay2219/FinRecon-Forge-4B

## Resumen

FinRecon-Forge-4B es un adaptador LoRA (PEFT) sobre el modelo base Qwen/Qwen3.5-4B, desarrollado por el usuario jay2219, especializado en la reconciliacion de cifras financieras en documentos regulatorios indios (presentaciones NSE, circulares RBI y SEBI). Su propuesta diferencial no es solo responder, sino mostrar evidencia verificable: cada respuesta combina una auditoria breve en texto con un registro JSON que incluye citas literales, unidades, formula y resultado, y un verificador Python determinista comprueba la aritmetica y que los numeros citados provienen del documento.

El adaptador pesa 0,4 GB y se distribuye en formato safetensors bajo licencia Apache 2.0, con soporte exclusivo de ingles. Es relevante ahora porque introduce un patron de "respuesta auditable" en el ambito financiero: el modelo debe declinar cuando la cifra no esta divulgada, lo que reduce el riesgo de alucinacion en tareas de cumplimiento normativo. El repositorio corresponde a la Ronda 1 de entrenamiento (con un 40% de datos de replay) y esta vinculado a otra revision del mismo adaptador en el repositorio `jay2219/adaption_indian_financial_reconciliat`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Qwen/Qwen3.5-4B |
| Parametros totales | No disponible (adaptador LoRA de 0,4 GB; el modelo base tiene ~4B) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (el autor menciona prompts de ~7.000 tokens con `prefill_chunk_size=2048` para evitar OOM en 16 GB) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se entrena mediante SFT con LoRA sobre Qwen/Qwen3.5-4B, con rango 64, alpha 128, dropout 0,1, tasa de aprendizaje 2e-4, 2 epocas y schedule coseno, aplicado a las proyecciones `q, k, v, o, gate, up, down`. El modelo base debe cargarse con `AutoModelForImageTextToText` (no con `AutoModelForCausalLM`), lo que indica que Qwen3.5-4B incorpora capacidad multimodal de entrada imagen-texto.

Los datos de dominio son 1.942 filas construidas a partir de 30 presentaciones y circulares publicadas antes del 1 de octubre de 2026, adaptadas con las herramientas de calidad de datos de Adaption y filtradas por el verificador: 1.270 reescrituras aceptadas y 672 sustituidas por filas verificadas, todas pasando el checker. Antes del entrenamiento se corrigieron 26 preguntas regulatorias con el significado invertido y se rechazaron 335 reescrituras que habian eliminado el valor calculado. El total reportado por AutoScientist es de 2.837 filas de entrenamiento, que incluyen datos de replay de dominio general mezclados con los de dominio financiero.

## Capacidades

- Generacion de texto con formato estructurado: produce una auditoria en texto y un bloque JSON con `answer_status`, `scope_verified`, `extracted_values`, `reconciliation` y `abstention_reason`.
- Extraccion y reconciliacion de cifras financieras con citas literales del documento fuente.
- Normalizacion de unidades y calculo aritmetico verificable.
- Capacidad de abstenerse cuando la cifra no esta divulgada en el documento (`unanswerable`, `partially_answerable`).
- Clasificacion de alcance contable (standalone frente a consolidated).
- Razonamiento multi-paso sobre tablas y secciones de un mismo documento (con debilidades en reconciliacion entre tablas).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo ingles.
- Capacidades especiales: el modelo base es multimodal (carga con `AutoModelForImageTextToText`), aunque la model card no detalla capacidades de vision del adaptador.

## Casos de uso

- Auditoria de estados financieros regulatorios: dado un PDF o texto extraido de una presentacion NSE, el modelo extrae la cifra solicitada, cita el fragmento literal y produce el JSON con la formula y el resultado, que luego pasa por el verificador Python para confirmar la aritmetica.
- Cumplimiento normativo en entidades financieras: el modelo declina explicitamente cuando una cifra no aparece en la circular RBI o SEBI, lo que permite construir flujos de revision donde las abstenciones se escalan a un analista humano.
- Reconciliacion standalone frente a consolidated: el modelo clasifica el alcance contable de cada cifra, util para detectar discrepancias entre estados individuales y consolidados en informes trimestrales.
- Generacion de informes de due diligence con trazabilidad: al incluir citas verbatim y unidades normalizadas, el output sirve como borrador auditable para equipos de analisis que necesitan justificar cada numero.
- Preguntas y respuestas sobre documentos largos: con prompts de hasta ~7.000 tokens y `prefill_chunk_size=2048`, el adaptador puede procesar secciones extensas de presentaciones con paginas de relleno (evaluado en el conjunto frozen C).
- Filtrado de ruido documental: el modelo mantiene precision cuando las preguntas relevantes estan enterradas entre paginas de relleno (87% de precision en frozen C frente al 61% del base), util para pipelines de extraccion sobre documentos regulatorios heterogeneos.
- Prototipado de asistentes financieros verificables: el esquema JSON y el verificador asociado sirven como plantilla para construir otros adaptadores de dominio con el mismo patron de "respuesta con evidencia".

## Benchmarks y rendimiento

Los resultados provienen de un examen congelado de 300 preguntas de presentaciones publicadas despues del 1 de octubre de 2026 (hasheado antes del entrenamiento y nunca usado para training o tuning), con un conjunto de desarrollo de 100 preguntas reservadas.

| Metrica | Base Qwen3.5-4B | FinRecon-Forge-4B |
|---|---|---|
| Precision de respuesta, dev | 55% | 82% |
| Precision de respuesta, frozen A (limpio) | 65% | 90% |
| Precision de respuesta, frozen B (empresas desconocidas, trampas no respondibles) | 68% | 94% |
| Precision de respuesta, frozen C (preguntas de A enterradas en paginas de relleno) | 61% | 87% |
| Totalmente verificado, dev | 0% | 78% |
| Totalmente verificado, frozen A / B / C | 0% / 0% / 0% | 84% / 51% / 77% |

La "precision de respuesta" exige el estado correcto y el valor final; "totalmente verificado" exige ademas formato exacto, evidencia, aritmetica y etiqueta de alcance. El base puntua 0% en verificacion porque no sigue el formato de salida.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el autor indica que con `prefill_chunk_size=2048` se evita OOM en prompts de ~7.000 tokens sobre una GPU de 16 GB (con el modelo base en float16).
- GPU recomendadas: no disponible; por el tamano del base (~4B) y el ejemplo en float16, una GPU de 16 GB es el minimo practico mencionado.
- Cabe en GPU consumer: si, segun el ejemplo del autor con 16 GB de VRAM.
- Opciones de despliegue: `transformers` + `peft` (cargando el base con `AutoModelForImageTextToText` y el adaptador con `PeftModel.from_pretrained`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se han publicado comparativas con modelos alternativos en la informacion disponible. La unica comparacion reportada es frente a su modelo base Qwen/Qwen3.5-4B (ver tabla de benchmarks). Existe una segunda revision del mismo adaptador en `jay2219/adaption_indian_financial_reconciliat` (Ronda 2, sin datos de replay), que empata con la Ronda 1 en dev (78% cada uno, p = 1,0) y no fue evaluada en el examen congelado.

## Limitaciones y advertencias

- Evaluado solo sobre texto extraido de documentos NSE, RBI y SEBI de un unico periodo; la generalizacion a otros mercados o periodos no esta demostrada.
- El verificador prueba que los numeros citados provienen del documento y que la aritmetica es correcta, pero no puede probar que el modelo eligio la linea contable correcta.
- No debe usarse para decisiones de inversion o cumplimiento sin revision humana.
- En frozen B, 39 de 44 preguntas standalone frente a consolidated fallan solo en la etiqueta de alcance (la clave indica `not_applicable` y el modelo responde `consolidated` o `standalone`); la puntuacion estricta se reporta tal cual.
- Frozen C se ejecuto con filtro de densidad de paginas y A sin el, por lo que la comparacion A frente a C no es una prueba pura de ruido (84% a 77%, 9 perdidas frente a 2 ganancias, McNemar p = 0,065).
- Areas mas debiles: reconciliacion entre tablas (52% en dev) y presentaciones de energia, telecomunicaciones y consumo (42%).
- Los splits tienen 100 preguntas cada uno, por lo que los intervalos de confianza son amplios.
- Solo soporta ingles.
- Los documentos y circulares pertenecen a sus editores; la licencia Apache 2.0 cubre el adaptador, no los datos fuente.
- El adaptador requiere cargar el modelo base Qwen/Qwen3.5-4B con `AutoModelForImageTextToText`; usar `AutoModelForCausalLM` no funciona.

## Enlaces

- Hugging Face: https://huggingface.co/jay2219/FinRecon-Forge-4B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Repositorio relacionado (Ronda 2): https://huggingface.co/jay2219/adaption_indian_financial_reconciliat
- Demo interactiva (Space): https://huggingface.co/spaces/jay2219/finrecon-forge-4b
- Kaggle: https://www.kaggle.com/models/jay9122/finrecon-forge-4b
