# EmergenceMachines/psi-recipe-qwen3.5-0.8b-maths-edit

## Resumen

psi-recipe-qwen3.5-0.8b-maths-edit es una receta de edición en el espacio de pesos (weight-space edit) publicada por EmergenceMachines sobre el modelo base Qwen/Qwen3.5-0.8B. No se trata de un modelo entrenado de forma convencional, sino de una modificación determinista y verificable por hash de dos matrices `mlp.down_proj` (capas 15 y 19, 64 columnas cada una) mediante una proyección direccional con fuerza 6. En total cambian 130.134 valores y el resto de bytes del modelo construido son los del base original.

La receta forma parte del ecosistema Parameter Space Inspector (PSI), una herramienta de EmergenceMachine para inspeccionar, editar y comparar modelos en el espacio de parámetros. El objetivo declarado es reproducir un experimento publicado en el blog modelmeetsreality.xyz sobre si una IA puede "arreglar" las matemáticas de Qwen, empaquetando la edición de forma que cualquiera pueda verificarla y reconstruirla sin confiar en la dirección de origen.

Su relevancia es metodológica: demuestra un flujo de trabajo reproducible para ediciones de pesos con verificación criptográfica (SHA-256 por tensor editado), algo poco habitual en el ecosistema de modelos. El modelo resultante es de propósito general para generación de texto, con foco en razonamiento matemático, y hereda la arquitectura y el contexto del base Qwen3.5-0.8B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen3.5-0.8B); edición sobre `mlp.down_proj` |
| Parametros totales | 0,8B (heredados del base; la edición no añade parámetros) |
| Parametros activos | no disponible (no se indica que el base sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (la receta se aplica en float32 y se redondea al dtype del archivo) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (heredado del base; la receta se distribuye como `recipe.json`) |

## Arquitectura y entrenamiento

El modelo base es Qwen3.5-0.8B, un transformer de 0,8 mil millones de parámetros. Sobre él se aplica una edición direccional en el espacio de pesos: en cada capa listada (15 y 19), las 64 columnas indicadas de `mlp.down_proj` se transforman según la regla `W[:, j] − strength · u (u · W[:, j])`, donde `u` es un vector unitario registrado por capa y `strength = 6`. Con fuerza 1 se elimina la componente en la dirección `u` (ablación direccional); con fuerza 6 se invierte cinco veces, de ahí el "reversed x5" del título.

No hay entrenamiento adicional ni RLHF/DPO: la edición es puramente algebraica y determinista. El paquete incluye `recipe.json`, que especifica el base (repo y commit `2fc06364715b967f1860aea9cf38778875588b17`), las capas, el vector unitario, las columnas por capa, la fuerza, las matrices afectadas (`mlp.down_proj`, `attn` o `both`) y el SHA-256 que debe tener cada tensor editado. La construcción se realiza en float32 y se redondea una sola vez al dtype del archivo. El script `src/verify_lineage.py` permite comprobar las afirmaciones de linaje.

## Capacidades

- Generación de texto de propósito general, heredada del base Qwen3.5-0.8B.
- Razonamiento matemático: la edición está diseñada específicamente para alterar el comportamiento del modelo en tareas de matemáticas.
- Edición direccional verificable: permite ablación (fuerza 1) o inversión (fuerza 6) de una dirección concreta en el espacio de pesos.
- Carga como dirección en Attractor lab para puntuar el modelo con la dirección extraída a distintas fuerzas.
- Comparación con otros modelos mediante `cut.json` en Tipping point.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo thinking, visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Investigación en interpretabilidad: estudiar cómo una dirección concreta en `mlp.down_proj` afecta al rendimiento matemático, comparando el modelo editado con el base en la misma batería de problemas.
- Reproducción de experimentos: reconstruir la edición a partir de `recipe.json` y verificar por SHA-256 que los tensores resultantes coinciden, sin depender de la integridad del repositorio de origen.
- Ablación controlada: aplicar la misma dirección con fuerza 1 para eliminar la componente y medir el efecto opuesto al de la edición publicada.
- Evaluación de robustez: usar la receta como caso de prueba de pipelines que detectan modificaciones de pesos no entrenadas.
- Docencia y divulgación: ilustrar con un caso real y pequeño (0,8B) cómo funciona una edición direccional en el espacio de parámetros.
- Integración en flujos PSI: importar la receta en Commons, construirla y compararla con otros modelos mediante `cut.json` y Tipping point.
- Análisis de linaje: ejecutar `verify_lineage.py` para auditar la cadena base → edición → hash en entornos de investigación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; para un modelo de 0,8B en fp16 se sitúa típicamente en torno a 2 GB, pero no se confirma en la ficha del autor.
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: no confirmado en la información disponible.
- Opciones de despliegue: Parameter Space Inspector (setup B, motor interno); línea de comandos con `src/recipes.py` (import, check, build); Attractor lab para cargarlo como dirección. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| psi-recipe-qwen3.5-0.8b-maths-edit | 0,8B | no disponible | Edición de pesos sobre Qwen3.5-0.8B | apache-2.0 | Hugging Face (receta) |
| Qwen/Qwen3.5-0.8B (base) | 0,8B | no disponible | Modelo entrenado | no disponible | Hugging Face |
| Otras recetas PSI de EmergenceMachines | no disponible | no disponible | Ediciones de pesos | no disponible | Hugging Face |

## Limitaciones y advertencias

- No es un modelo entrenado: es una receta de edición; el comportamiento final depende enteramente del base Qwen3.5-0.8B.
- La edición afecta solo a 130.134 valores en dos capas; no cabe esperar mejoras generales, sino un cambio acotado en la dirección editada.
- El efecto sobre matemáticas no está cuantificado con benchmarks en la información disponible; cualquier afirmación de mejora debe verificarse empíricamente.
- La reproducibilidad exige fijar el commit del base y verificar los SHA-256 de los tensores editados; sin esa comprobación no hay garantía de linaje.
- Licencia apache-2.0 declarada, pero conviene revisar también la licencia del modelo base para uso comercial.
- Idiomas soportados no documentados; el comportamiento multilingüe no está garantizado.
- Riesgo de alucinación y sesgos: no evaluado en la información disponible.
- Solo 3 descargas y 0 likes en el momento de la consulta: ecosistema muy pequeño, sin validación comunitaria amplia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/EmergenceMachines/psi-recipe-qwen3.5-0.8b-maths-edit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Estudio de referencia: https://modelmeetsreality.xyz/blog/did-an-ai-really-fix-qwens-maths/
- Parameter Space Inspector: https://emergencemachine.com
- Receta directa: `hf://EmergenceMachines/psi-recipe-qwen3.5-0.8b-maths-edit/recipe.json`
