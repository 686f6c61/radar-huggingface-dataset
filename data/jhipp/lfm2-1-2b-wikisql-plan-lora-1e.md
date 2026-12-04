# jhipp/LFM2-1.2B-WikiSQL-Plan-LoRA-1E

## Resumen

LFM2-1.2B-WikiSQL-Plan-LoRA-1E es un conjunto de seis adaptadores LoRA entrenados sobre el modelo base LiquidAI/LFM2-1.2B para una tarea muy acotada de text-to-SQL: generar un plan en lenguaje natural controlado (o en formato tipado) que describa una unica operacion de filtrado numerico y una agregacion sobre una sola tabla. No es un modelo de SQL general, sino un experimento de investigacion centrado en el subconjunto WikiSQL. El autor es jhipp y el repositorio se publica bajo la licencia del modelo base, lfm-open-license-v1.0.

El interes tecnico esta en el enfoque: en lugar de generar SQL directamente, los adaptadores producen planes intermedios (en ingles controlado o en formato tipado) que despues pueden traducirse a consultas ejecutables. Se entrenaron seis variantes (dos estilos de salida por tres semillas) durante una sola epoca sobre 1.718 preguntas de WikiSQL, lo que permite estudiar la variabilidad entre semillas y la sensibilidad al reordenamiento de columnas.

Al ser un adaptador LoRA sobre un modelo de 1.200 millones de parametros, el coste de inferencia y de almacenamiento es bajo, lo que lo hace adecuado como banco de pruebas para investigacion sobre parsing semantico y robustez, mas que como solucion de produccion para text-to-SQL general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre el transformer LiquidAI/LFM2-1.2B |
| Parametros totales | adaptador LoRA sobre un modelo base de 1,2 mil millones de parametros (el numero exacto de parametros del adaptador no esta disponible) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base LFM2-1.2B, no especificada en la informacion proporcionada) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | lfm-open-license-v1.0 |
| Formato de pesos | safetensors (adaptadores PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de bajo rango (PEFT) montado sobre LiquidAI/LFM2-1.2B. Se entrenaron seis adaptadores independientes: dos estilos de salida (planes en ingles controlado y planes en formato tipado) por tres semillas distintas, todos durante una unica epoca sobre 1.718 preguntas del conjunto WikiSQL. La tarea objetivo es estrictamente limitada: un filtro numerico y una agregacion sobre una sola tabla.

No se especifican en la informacion disponible el rango del LoRA, la tasa de aprendizaje, la composicion exacta del dataset mas alla de WikiSQL ni si se aplicaron tecnicas de RLHF o DPO (no procede en un ajuste supervisado de este tipo). La innovacion principal es metodologica: la salida es un plan intermedio verificable en lugar de SQL directo, y se evalua la robustez frente al reordenamiento de columnas, detectando que algunos planes individuales cambian aunque la precision media apenas se mueva.

## Capacidades

- Generacion de planes de consulta en ingles controlado para operaciones de filtrado numerico y agregacion sobre una tabla.
- Generacion de planes en formato tipado como alternativa al lenguaje natural controlado.
- Traduccion de preguntas en ingles a una representacion intermedia ejecutable sobre SQLite (el demo incluye un ejemplo con SQLite).
- Capacidades multilingues: solo ingles.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible; la tarea es de un solo paso.
- Capacidades especiales: seis adaptadores (dos estilos por tres semillas) para comparacion experimental; demo con modo offline que incluye parser y ejemplo SQLite sin pesos.

## Casos de uso

- Investigacion sobre parsing semantico text-to-SQL: usar los seis adaptadores como linea base reproducible para estudiar variabilidad entre semillas y entre formatos de salida.
- Estudio de robustez al reordenamiento de columnas: comparar como cambian los planes generados cuando se permutan columnas de la tabla, aprovechando que el autor documenta este fenomeno.
- Generacion de planes intermedios auditables: producir un plan en ingles controlado que un humano pueda revisar antes de traducirlo a SQL, en entornos donde la trazabilidad es importante.
- Prototipado de pipelines text-to-SQL acotados: para consultas de una sola tabla con un filtro numerico y una agregacion, integrar el adaptador como primer eslabon y validar con el parser incluido en el demo.
- Docencia y experimentacion con PEFT: servir como ejemplo practico de ajuste LoRA de una sola epoca sobre un dataset pequeno y tarea bien definida.
- Pruebas de concepto en hardware modesto: al ser un adaptador sobre un modelo de 1,2B, permite experimentar en GPUs de gama consumer (el demo se valido en una NVIDIA L4).

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Precision en 200 preguntas reservadas (tabla original y tabla modificada) | 136–147 aciertos con los adaptadores frente a 116 del parser supervisado en CPU |
| Comparacion entre formatos de salida | ningun formato gano claramente |
| Prueba de humo (NVIDIA L4, ingles controlado, semilla 21) | genero "Return the MAX of column 1 where column 0 is greater than 5."; la consulta SQLite devolvio 11.0 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; al tratarse de un adaptador sobre un modelo de 1,2B, la inferencia en precision reducida es viable en GPUs de gama consumer, aunque no se proporcionan cifras concretas.
- GPU recomendadas: el autor valido el demo en una NVIDIA L4; no se especifican otras.
- Cabe en GPU consumer: previsiblemente si, dado el tamano del modelo base, aunque no se confirma con cifras en la informacion disponible.
- Opciones de despliegue: PEFT con PyTorch (libreria declarada); el demo se ejecuta con `python demo.py`. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM2-1.2B-WikiSQL-Plan-LoRA-1E | LoRA sobre 1,2B | no disponible | Plan intermedio text-to-SQL (WikiSQL acotado) | lfm-open-license-v1.0 | Hugging Face (0 descargas) |
| LiquidAI/LFM2-1.2B (base) | 1,2B | no disponible | Modelo generativo de proposito general | lfm-open-license-v1.0 | Hugging Face |
| Parser supervisado en CPU (referencia del autor) | no aplica | no aplica | Parsing determinista | no disponible | Referencia interna del estudio |

No se dispone de datos suficientes para comparar con otros adaptadores text-to-SQL publicos en la informacion proporcionada.

## Limitaciones y advertencias

- Tarea muy restringida: solo cubre un filtro numerico y una agregacion sobre una sola tabla; no es SQL general ni soporta joins, subconsultas ni multiples condiciones.
- Solo ingles: el modelo no esta entrenado ni evaluado en castellano ni en otros idiomas.
- Robustez limitada: algunos planes individuales cambian tras reordenar columnas aunque la precision media apenas varie, lo que indica sensibilidad estructural.
- Sin datos de sesgo, alucinacion ni evaluaciones de seguridad en la informacion disponible.
- Entrenado con una sola epoca sobre 1.718 preguntas: dataset pequeno que limita la generalizacion.
- Licencia lfm-open-license-v1.0: es necesario revisar sus terminos para uso comercial, ya que no es una licencia permisiva estandar.
- Repositorio sin descargas ni likes y con fecha de creacion futura en los metadatos; tratarlo como experimento de investigacion, no como solucion lista para produccion.
- Los benchmarks presentados por el autor son internos (200 preguntas reservadas) y no comparables con metricas estandar de la industria.

## Enlaces

- Hugging Face: https://huggingface.co/jhipp/LFM2-1.2B-WikiSQL-Plan-LoRA-1E
- Guia del autor (setup, prompts y resultados por semilla): https://huggingface.co/jhipp/LFM2-1.2B-WikiSQL-Plan-LoRA-1E/blob/main/GUIDE.md
- Modelo base: https://huggingface.co/LiquidAI/LFM2-1.2B
- Licencia upstream: https://huggingface.co/LiquidAI/LFM2-1.2B/blob/main/LICENSE
