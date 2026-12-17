# devabuilds/forge-31B-E2

## Resumen

forge-31B-E2 es un adaptador de modelo de decisión textual desarrollado por devabuilds, construido sobre el modelo base torchcast-ai/torchcast-decision-31b. No es un modelo generativo al uso: devuelve probabilidades sobre opciones discretas, respuestas binarias y valoraciones ordinales, sin generar justificación textual. El adaptador se pliega en los pesos BF16 del modelo padre en tiempo de carga, por lo que no añade una rama de inferencia separada.

El modelo conserva los 60 bloques de texto del decoder padre, con un total de 30.697.485.056 parámetros incluyendo su readout restringido. El adaptador aporta 8.347.648 coeficientes de rango 16 que se integran en los pesos base. La arquitectura subyacente es un transformer decoder de tipo Torchcast, orientado a tareas de decisión y clasificación más que a generación libre.

Su relevancia radica en el enfoque: en lugar de un LLM conversacional, ofrece un motor de decisión calibrado que puede ejecutarse offline tras descargar el repositorio y el padre fijado en una revisión concreta. Requiere un loader específico del repositorio y no es un checkpoint PEFT estándar. Está pensado para entornos donde se necesita una probabilidad sobre opciones concretas (clasificación, ranking, decisión binaria) con control explícito de la política de decisión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder (Torchcast) con readout restringido y adaptador de rango 16 plegado en BF16 |
| Parametros totales | 30.697.485.056 (incluyendo readout restringido); el motor final almacena 30.697.485.059 valores |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 16.384 tokens (el renderer del padre trunca entradas superiores) |
| Tipos de cuantizacion | No disponible (inferencia en BF16) |
| Idiomas soportados | Multilingüe (etiqueta declarada; no se detallan idiomas concretos) |
| Licencia | Apache 2.0 |
| Formato de pesos | Pesos PyTorch/BF16 con loader propio del repositorio (no es PEFT estándar) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder Torchcast de 60 bloques de texto con un readout restringido que produce distribuciones de probabilidad sobre opciones, respuestas binarias o escalas ordinales. El adaptador de rango 16 (8.347.648 coeficientes) se pliega en los pesos BF16 en el momento de la carga, de modo que no existe una rama de inferencia adicional. La inferencia se ejecuta con CUDA graphs habilitadas por defecto para peticiones cortas, con opción `--eager` para deshabilitarlas.

El entrenamiento utilizó 4.096 ejemplos de una ejecución con semilla 541. La pérdida emparejada compara cambios de probabilidades de decisión y objetivos cuando cambia la evidencia. La supervisión de estado intermedio, cuando se usó, se elimina en inferencia. La selección y el ajuste de temperatura emplean particiones distintas de un conjunto de desarrollo. Las fuentes de entrenamiento incluyen material escrito filtrado de DecisionBank, decisiones sintéticas, MASSIVE, Amazon Shopping Queries y ejemplos de entrenamiento de When2Call. El repositorio no incluye esos datasets.

## Capacidades

- Clasificación de texto: devuelve probabilidades sobre un conjunto de opciones definidas en la consulta.
- Decisión binaria: respuestas sí/no con política de decisión explícita (por defecto, un ganador no empatado recibe al menos 0,801 de probabilidad).
- Valoraciones ordinales: puntuaciones en escalas ordenadas.
- Modo `--forecast` o `commit=False`: devuelve probabilidades sin proyectar, útil cuando se prefiere no aplicar la política de decisión.
- Procesamiento multilingüe (etiqueta declarada; cobertura no detallada).
- Soporte de más de 26 opciones mediante grupos solapados y pasadas adicionales.
- Interfaz JSON Lines para uso directo, con informes de probabilidades brutas, probabilidades entregadas y recuento de tokens.
- Adaptador JevBench: carga mediante `serve.load(parent_path)` y método `run(task)` con el harness de evaluación instalado.
- No genera justificación textual ni texto libre.

## Casos de uso

- Enrutamiento de tickets de soporte: el modelo recibe el texto del ticket y un conjunto de categorías (por ejemplo, reembolso, cambio, incidencia técnica) y devuelve probabilidades por categoría, permitiendo asignar el ticket con un umbral de confianza configurable.
- Moderación de contenido con decisión binaria: clasifica si un texto cumple o incumple una política concreta, con la política de decisión por defecto (0,801) o en modo `--forecast` para revisión humana posterior.
- Clasificación de consultas de búsqueda en comercio electrónico: aprovecha el entrenamiento con Amazon Shopping Queries para asignar consultas a categorías de producto o intenciones de compra.
- Detección de cuándo llamar a una herramienta o API: el entrenamiento con When2Call lo hace adecuado para decidir si una petición requiere invocar una función externa frente a responder directamente.
- Evaluación de calidad ordinal: asignar puntuaciones en escalas ordenadas a respuestas o documentos, útil en pipelines de anotación y control de calidad.
- Análisis de sentimiento o intención multilingüe: con la etiqueta multilingüe y el entrenamiento sobre MASSIVE, puede clasificar intenciones en varios idiomas en un único motor offline.
- Sistemas de decisión offline en entornos aislados: al ejecutarse sin conexión tras descargar el padre y el adaptador, encaja en despliegues con requisitos de privacidad o sin acceso a red.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que las puntuaciones públicas no pueden establecer un ranking sobre elementos sellados y que los ejemplos de evaluación públicos heredados fueron inspeccionados durante el desarrollo.

## Requisitos de hardware

- Configuración prevista: una GPU de 80 GB o dos GPU de 40 GB.
- Inferencia en BF16 con 30.697.485.056 parámetros; no se documentan cuantizaciones alternativas.
- No cabe en GPU de consumo (RTX 4090 de 24 GB) en BF16 sin cuantización, que no está disponible.
- Despliegue mediante el loader propio del repositorio (`serve.py`), con CUDA graphs habilitadas por defecto y opción `--eager`.
- Una petición a la vez; el rendimiento depende del hardware, la longitud y el calentamiento.
- Latencia y throughput concretos: no disponibles.

## Comparativa con modelos similares

No disponible. La model card no proporciona comparativas con modelos alternativos de la misma categoría, y no se dispone de datos de rendimiento de forge-31B-E2 que permitan una comparación rigurosa.

## Limitaciones y advertencias

- No genera justificación textual; solo devuelve probabilidades y decisiones.
- La política de decisión por defecto (mínimo 0,801 para un ganador binario no empatado) puede empeorar la calibración; usar `--forecast` o `commit=False` si se necesitan probabilidades sin proyectar.
- Entradas superiores a 16.384 tokens se truncan mediante el renderer del padre.
- Más de 26 opciones requieren grupos solapados y pasadas adicionales.
- No es un checkpoint PEFT estándar; requiere el loader específico del repositorio.
- Las fuentes de entrenamiento contienen errores y su cobertura es desigual.
- El filtrado no puede descartar todas las paráfrasis ni la exposición previa a través del modelo padre.
- Los ejemplos de evaluación públicos heredados fueron inspeccionados durante el desarrollo, lo que introduce riesgo de contaminación.
- No se detallan sesgos conocidos ni idiomas concretos cubiertos.
- Licencia Apache 2.0 permite uso comercial, pero no se implica afiliación ni respaldo de los creadores del modelo padre ni de los publicadores de benchmarks.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/devabuilds/forge-31B-E2
- Modelo padre (revisión fijada): https://huggingface.co/torchcast-ai/torchcast-decision-31b/tree/9f59dd971a096d7082690a5cda5aa63561473fc9
- Dataset DecisionBank: https://huggingface.co/datasets/jgeuter/DecisionBank
- Dataset MASSIVE: https://huggingface.co/datasets/AmazonScience/massive
- Dataset Amazon Shopping Queries: https://github.com/amazon-science/esci-data
- Dataset When2Call: https://huggingface.co/datasets/nvidia/When2Call
