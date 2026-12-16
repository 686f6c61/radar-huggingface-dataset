# leemonta9482/esc-assistant-e2b

## Resumen

ESC-assistant-e2b es un adaptador LoRA de tipo structured-output, desarrollado por el usuario leemonta9482, que convierte frases en lenguaje natural de un administrador en una única línea de JSON con un esquema fijo. Se construye sobre el modelo base google/gemma-4-E2B-it y está diseñado para el sistema de cartelería de aulas universitarias ESC (관리자 AI 비서, asistente de administración de aulas). El modelo no calcula fechas, no valida ni aplica cambios: esas tareas las realiza el servidor, y el modelo solo mapea expresiones del texto a los campos del formulario.

El modelo está afinado con LoRA sobre el modelo base y posteriormente cuantizado, con webllm como herramienta de ejecución. El repositorio ocupa 3,9 GB, declara licencia Apache-2.0 y está orientado exclusivamente al idioma coreano (ko). Su relevancia radica en que demuestra un patrón de despliegue en el que un modelo pequeño y cuantizado, ejecutado en el navegador mediante WebGPU, resuelve una tarea de extracción estructurada con alta precisión y errores de formato nulos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base google/gemma-4-E2B-it) con adaptador LoRA fusionado y cuantizado |
| Parametros totales | No disponible (el modelo base es de 2B, segun el sufijo E2B) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Cuantizado tras la fusion del LoRA; el tipo concreto no está disponible (ejecución con webllm) |
| Idiomas soportados | Coreano (ko) |
| Licencia | Apache-2.0 |
| Formato de pesos | No disponible (repositorio de 3,9 GB; no se detalla si safetensors, GGUF u otro) |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-E2B-it, un transformer de la familia Gemma 4 de aproximadamente 2B de parámetros, y se le aplica un ajuste fino con LoRA que después se fusiona con los pesos base y se cuantiza. La tarea es de extracción estructurada: la entrada es una instrucción de sistema más una línea con el prefijo `관리자:` (administrador) y, si existe, un prefijo de estado proporcionado por el servidor; la salida es una única línea de JSON conforme a un esquema de 18 operaciones. Las peticiones fuera de esas 18 operaciones deben devolverse como `unknown`.

El conjunto de entrenamiento consta de 10.462 frases: 5.262 escritas directamente en estilo de administrador (generadas por un subagente de Claude, con comprobación automática y revisión humana por muestreo) más 5.200 ejemplos y variantes construidos a partir de plantillas de frase con valores ficticios. No se incluyen nombres reales de personas ni de escuelas, ni registros operativos reales. El conjunto de prueba tiene 305 frases (300 escritas por IA en estilo de administrador y 5 de administradores reales), excluidas del entrenamiento junto con frases similares.

## Capacidades

- Conversión de frases en lenguaje natural a JSON de una sola línea según un esquema fijo.
- Clasificación de intención entre 18 operaciones predefinidas y devolución de `unknown` fuera de ese conjunto.
- Extracción de campos (fechas, periodos, valores) a partir de expresiones del administrador.
- Salida estrictamente estructurada, con formato JSON validable por el servidor.
- Soporte de estado conversacional mediante un prefijo de estado que aporta el servidor.
- Ejecución en cliente mediante WebGPU (webllm), sin necesidad de servidor de inferencia dedicado.
- No se documentan capacidades de razonamiento general, código, matemáticas, visión, audio, tool calling ni agentes.

## Casos de uso

- Asistente de administración de cartelería de aulas: el modelo traduce la frase del administrador a una operación JSON que el servidor valida y aplica tras la pantalla de confirmación, lo que permite gestionar altas, modificaciones y consultas sin formularios manuales.
- Despliegue en navegador con WebGPU: al ejecutarse con webllm sobre el modelo cuantizado, permite ofrecer el asistente en el propio cliente del administrador, con una latencia media documentada de 2172 ms en un PC de desarrollo con RTX 5070 Ti.
- Clasificación de intención en un flujo de chat administrativo: la precisión del 96,3% en intención permite enrutar la solicitud a la operación correcta y rechazar peticiones no soportadas mediante `unknown`.
- Extracción de campos en peticiones de una sola frase: la precisión del 90,3% por campo y el 86,1% de coincidencia completa del formulario lo hacen adecuado para prellenar formularios que el administrador revisa antes de confirmar.
- Integración en un pipeline de validación en servidor: con un 0,0% de errores de formato y un 0,0% de errores peligrosos (añadir o modificar convertido en borrado), la salida puede parsearse de forma fiable y someterse a comprobaciones adicionales.
- Prototipado de asistentes estructurados multilingües: sirve como referencia de un flujo completo (modelo base pequeño, LoRA, fusión, cuantización y ejecución en cliente) replicable para otros dominios administrativos.

## Benchmarks y rendimiento

Evaluación sobre 381 frases de prueba humanas y de contrato, realizada con esta versión cuantizada:

| Metrica | Valor |
|---|---|
| Precision de intencion (intent) | 96,3% |
| Precision de campo (칸) | 90,3% |
| Coincidencia completa del formulario | 86,1% |
| Errores de formato | 0,0% |
| Errores peligrosos (añadir/modificar convertido en borrar) | 0,0% |
| Respuesta media (Chrome WebGPU, RTX 5070 Ti) | 2172 ms |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el modelo base es de aproximadamente 2B de parámetros y el repositorio ocupa 3,9 GB, por lo que la inferencia cuantizada cabe en GPUs de consumo.
- GPU recomendadas: no se especifican; la medición de latencia se realizó en una RTX 5070 Ti con Chrome WebGPU.
- Compatibilidad con GPU de consumo: el despliegue documentado es en navegador con WebGPU, lo que implica ejecución en GPU de consumo compatibles con WebGPU.
- Opciones de despliegue: webllm (documentada por el autor); no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 2172 ms de respuesta media en el entorno de prueba indicado; el throughput no está disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ESC-assistant-e2b | ~2B (base Gemma 4 E2B) | No disponible | Extraccion estructurada coreano, LoRA cuantizado | Apache-2.0 | Hugging Face |
| google/gemma-4-E2B-it | ~2B | No disponible | Modelo base instructivo generalista | No disponible en la informacion | Hugging Face |
| Alternativas de extraccion estructurada | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Versión de prueba (v0.2.0): no alcanza los objetivos de aceptación declarados (intención 97%, campo 95%, coincidencia completa 90%); respecto a v0.1.0 mejora intención en 9,7 puntos, campo en 10,9 puntos y reduce los errores peligrosos del 0,7% al 0%.
- Falla ocasionalmente en correcciones expresadas después de la pantalla de confirmación y en expresiones de periodo como "esta semana" u "por la tarde".
- Solo cubre 18 operaciones definidas; cualquier otra petición se devuelve como `unknown`.
- La salida es una propuesta: requiere validación en servidor y confirmación del administrador antes de aplicarse.
- Idioma limitado al coreano; no se documenta soporte multilingüe.
- Los datos de entrenamiento son sintéticos en su mayoría (frases generadas por IA y valores ficticios), con solo 5 frases de administradores reales en el conjunto de prueba, lo que puede limitar la generalización a estilos reales.
- Licencia Apache-2.0 declarada, sujeta a la licencia del modelo base google/gemma-4-E2B-it, cuyos términos no se detallan en la información disponible.
- No se documentan sesgos conocidos ni tasas de alucinación fuera de las métricas de evaluación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/leemonta9482/esc-assistant-e2b
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Herramienta de ejecución mencionada: webllm (sin enlace en la información disponible)
