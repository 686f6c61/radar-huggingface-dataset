# MinatoKun/correcteur-contextuel-fr

## Resumen

Correcteur contextuel du français es un modelo de corrección gramatical del francés desarrollado por MinatoKun, especializado en errores contextuales que un corrector ortográfico convencional no detecta (por ejemplo, confusión entre "à" y "a", concordancias a distancia entre frases, uso del subjuntivo o parónimos). Se construye sobre el modelo base moussaKam/mbarthez y se distribuye como un adaptador LoRA fusionado sobre el modelo principal, con una cabeza de detección opcional que indica dónde están los errores y de qué categoría son.

El modelo trata la corrección como una tarea de traducción secuencia a secuencia: el codificador lee el párrafo completo (aprovechando el contexto interfrase para las concordancias) y el decodificador reescribe el párrafo corregido. Incluye además piezas LoRA opcionales (~35 MB) que permiten especializar el modelo a un dominio concreto sin modificar los pesos base; se proporciona una pieza de demostración para mantenimiento industrial.

Es relevante porque aborda un problema práctico poco cubierto por los modelos generalistas: la corrección contextual en francés con control sobre cuándo reescribir (umbral de confianza de 0,9) y capacidad de detectar errores por categoría. El repositorio ocupa 1,9 GB y la licencia es CC BY-SA 4.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | mBART (codificador-decodificador tipo BART), 12 capas de codificador y 12 de decodificador, dimensión 1.024, 16 cabezas de atención, FFN de 4.096, vocabulario de 101.122 subtokens |
| Parámetros totales | ~460 M (modelo base mBARThez); la pieza LoRA añade 8,65 M de parámetros |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos en safetensors; compatible con cuantización estándar de transformers, no especificada por el autor) |
| Idiomas soportados | francés (fr) |
| Licencia | cc-by-sa-4.0 |
| Formato de pesos | safetensors (librería transformers; también incluye adaptadores PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo se basa en mBARThez, una variante de mBART con 12 capas de codificador y 12 de decodificador, dimensión 1.024, 16 cabezas de atención, FFN de 4.096 y un vocabulario de 101.122 subtokens (~460 M de parámetros). La corrección se formula como traducción del texto con errores al texto correcto: el codificador procesa el párrafo entero para que el contexto de otras frases sirva para las concordancias a distancia, y el decodificador genera el párrafo corregido mediante búsqueda por haz de tamaño 4.

Sobre el codificador se añade una cabeza de detección lineal (1024 → 7) que clasifica cada token en 7 clases (correcto o una de 6 categorías de error). Se entrena de forma conjunta con la corrección: la pérdida total es la pérdida de corrección más 0,5 veces la pérdida de detección. Esta cabeza permite señalar los errores y decidir si un párrafo debe reescribirse (umbral 0,9), limitando las modificaciones en textos correctos.

El entrenamiento se realizó en tres etapas sobre 2 GPU T4 (Kaggle), en media precisión: (1) base "v4" partiendo de mBARThez con párrafos de Wikipedia con errores inyectados en 6 categorías más párrafos correctos, entrenando todo el modelo y la cabeza de detección; (2) etapa "E2" con correcciones reales de historiales de Wikipedia (French GEC, WiCoPaCo), 20 % de párrafos correctos y 20 % sintéticos, retirando pares il/elle fuera de contexto; (3) pieza LoRA "rares" con 100.000 errores reales y 100.000 errores raros sintéticos (concordancias a distancia, subjuntivo, parónimos), entrenando solo la pieza y fusionándola después. La tasa de aprendizaje fue 2e-5 para el ajuste completo y 2e-4 para las piezas LoRA. Las piezas LoRA (rango 16, α 32) se aplican sobre 192 capas lineales (q_proj, k_proj, v_proj, out_proj de atención y atención cruzada, fc1 y fc2 de las FFN). Se descartó una aproximación MoE (Branch-Train-MiX con 2 o 3 expertos y router) por obtener peor resultado (0,805 frente a 0,821 en errores reales) y mayor peso.

## Capacidades

- Generación de texto para corrección gramatical contextual en francés: errores que un corrector ortográfico no detecta (confusión à/a, concordancias a distancia, subjuntivo, parónimos).
- Detección de errores por token con clasificación en 7 clases (correcto o una de 6 categorías) y nivel de confianza.
- Decisión de reescritura mediante umbral (0,9) para evitar modificar textos ya correctos.
- Especialización por dominio mediante piezas LoRA opcionales (~35 MB) activables, ajustables en intensidad y removibles sin alterar el modelo base.
- Pieza LoRA de demostración incluida para mantenimiento industrial.
- Búsqueda por haz (beam search) de tamaño 4 en la generación.
- No dispone de tool calling, capacidades de agente, visión, audio ni modo de razonamiento extendido.
- Capacidad multilingüe limitada al francés.

## Casos de uso

- Corrección de textos editoriales en francés: el modelo procesa párrafos completos y aprovecha el contexto interfrase para resolver concordancias a distancia (por ejemplo, "Il a été réparé" referido a "la machine"), algo que un corrector ortográfico no puede hacer.
- Revisión de documentación técnica: con la pieza LoRA de mantenimiento industrial como ejemplo, se puede entrenar una pieza propia sobre textos de un dominio (manuales, informes) y activarla sin tocar el modelo base.
- Preprocesado en pipelines de publicación web o CMS: la cabeza de detección permite filtrar solo los párrafos con errores (umbral 0,9) antes de reescribir, reduciendo modificaciones innecesarias en contenido ya correcto.
- Herramienta de asistencia a la escritura en francés: integración en editores mediante el módulo `correcteur.py` (funciones `corriger` y `detecter`) para señalar errores por categoría y proponer la corrección.
- Control de calidad en corpus de aprendizaje: la detección por token y categoría permite auditar textos de Wikipedia o corpus similares para localizar errores contextuales de forma automática.
- Corrección de correos y comunicaciones internas en francés: el modelo es lo bastante ligero (~460 M de parámetros) para ejecutarse en GPU consumer o incluso CPU con cuantización, lo que facilita el despliegue en entornos de oficina.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

El único dato numérico de evaluación mencionado en la model card es la comparación interna entre la aproximación MoE descartada y la pieza LoRA: 0,805 frente a 0,821 sobre errores reales. No se especifica la métrica ni el conjunto de evaluación.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con ~460 M de parámetros en fp16 el modelo requiere aproximadamente 1 GB de pesos, más overhead de activaciones y búsqueda por haz.
- GPU recomendadas: el entrenamiento se realizó en 2 GPU T4 (Kaggle); para inferencia es suficiente una GPU consumer.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU con al menos 2-4 GB de VRAM (por ejemplo, GTX 1650, RTX 3060, RTX 4090), aunque el autor no publica cifras concretas.
- Opciones de despliegue: transformers (librería indicada), con dependencias `sentencepiece`, `safetensors`, `huggingface_hub` y `peft`; el módulo `correcteur.py` del repositorio encapsula la carga. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Correcteur contextuel du français | ~460 M | no disponible | Corrección gramatical contextual en francés | CC BY-SA 4.0 | Hugging Face (MinatoKun/correcteur-contextuel-fr) |
| mBARThez (modelo base) | ~460 M | no disponible | Modelo generativo francés (base) | no disponible en la información | Hugging Face (moussaKam/mbarthez) |
| Alternativas específicas de GEC en francés | no disponible | no disponible | Corrección gramatical | no disponible | no disponible |

No se dispone en la información proporcionada de datos de rendimiento ni de especificaciones de modelos comparables de la misma categoría, por lo que la comparativa se limita al modelo base mBARThez del que deriva.

## Limitaciones y advertencias

- Solo soporta francés; no está pensado para otros idiomas.
- La licencia CC BY-SA 4.0 es copyleft: obliga a compartir las obras derivadas bajo la misma licencia y a dar atribución, lo que puede condicionar el uso comercial.
- Riesgo de alucinación o reescritura indebida: el modelo reescribe párrafos completos y, aunque el umbral de 0,9 limita los cambios en textos correctos, existe riesgo de alterar contenido correcto; conviene revisar las salidas en producción.
- El modelo base tiene ~460 M de parámetros, por lo que su capacidad de razonamiento y de manejo de textos muy largos es limitada en comparación con modelos generativos de mayor tamaño.
- La longitud máxima de contexto no está documentada, lo que dificulta planificar el procesado de documentos largos.
- No se han publicado benchmarks independientes; la única referencia numérica es una comparación interna entre aproximaciones.
- La pieza LoRA de demostración (mantenimiento industrial) está entrenada con solo 2.368 párrafos técnicos, por lo que su cobertura es reducida y debe validarse antes de usarla en producción.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, lo que indica una adopción muy baja y ausencia de validación por la comunidad.
- Posible problema de compatibilidad de dependencias: la model card advierte de que PEFT puede señalar una versión incompatible de `torchao` en algunos entornos (Kaggle, Colab), con la solución de desinstalarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MinatoKun/correcteur-contextuel-fr
- Modelo base mBARThez: https://huggingface.co/moussaKam/mbarthez
- Módulo de uso `correcteur.py` (incluido en el repositorio del modelo): https://huggingface.co/MinatoKun/correcteur-contextuel-fr/blob/main/correcteur.py
