# EikESousA/tiquim

## Resumen

Tiquim es un modelo de generación de texto experimental de autor único (EikESousA), implementado en C11 y con una arquitectura propia de tipo transformer causal. Se distribuye bajo licencia MIT y está orientado exclusivamente al portugués (etiqueta `pt`). El repositorio ocupa 1,3 GB e incluye varios perfiles de pesos propios en formato `.tqm`, además de documentación extensa de ensayos sucesivos (del 0.1.0 al 0.2.0).

El perfil más reciente documentado, Tiquim 0.2.0, es un transformer causal de 197.056 parámetros con contexto de 1.024 tokens y vocabulario de 512 tokens BPE. La propia model card indica que este perfil fue reprobado para generación general con fuentes en la API, y que la importación automática y la calidad general están pendientes de revisión humana. Se trata, por tanto, de un proyecto de investigación y experimentación, no de un modelo listo para producción.

Su relevancia es acotada: sirve como banco de pruebas de arquitecturas y flujos de entrenamiento propios en C11, con cuantización int8 por fila y evaluación sobre corpus sintéticos y documentación de Python en portugués de Brasil.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer causal propio (posiciones aprendidas, RMSNorm, atención multihead, MLP ReLU, proyección de salida compartida con el embedding) |
| Parámetros totales | 197.056 (perfil 0.2.0 y referencia 0.1.3); 114.816 (perfil histórico 0.1.0) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 1.024 tokens (perfiles 0.1.3 y 0.2.0); 128 símbolos (perfil 0.1.0) |
| Tipos de cuantización | Pesos int8 por fila; activaciones y KV en float32 |
| Idiomas soportados | Portugués (pt), con datos pt-BR |
| Licencia | MIT |
| Formato de pesos | `.tqm` (formato propio); tamaño de archivo 210.956 bytes en 0.1.3/0.2.0 y 123.076 bytes en 0.1.0 |

Dimensiones del perfil 0.2.0: dimensión 64, tres capas, cuatro cabezas de atención, MLP de 128. Vocabulario de 512 tokens (perfiles 0.1.3 y 0.2.0) o 123 símbolos del alfabeto legado (0.1.0).

## Arquitectura y entrenamiento

El perfil 0.2.0 es un transformer causal con posiciones aprendidas, normalización RMSNorm, atención multihead, MLP con activación ReLU y proyección de salida compartida con la matriz de embedding. Los pesos se almacenan en int8 por fila, mientras que las activaciones y la caché KV se mantienen en float32. La implementación y el entrenamiento son propios, en C11, sin modelos externos en este perfil.

El corpus 0.2 contiene 43.367 registros de entrenamiento, 4.149 de desarrollo y 904 de test, combinando datos anteriores y ejemplos nuevos. Once páginas pt-BR de la documentación de Python se revisaron con un commit Git fijo y se particionaron por página antes de extraer 503/61/78 párrafos de train/dev/test. Las tareas de instrucciones y documentos son mayoritariamente autorales o sintéticas. Se ajustaron tres seeds sobre la misma referencia 0.1.3, con un presupuesto por seed de 1 millón de objetivos de lenguaje, 4 millones mixtos y 2 millones de pulido (21 millones en total, con pequeños excedentes de último lote). El derivado seleccionado interpola 12,5% de la referencia 0.1.3 y 87,5% del pulido 44, sin tokens adicionales ni aumento de la red; el candidato se eligió en dev y se congeló antes de la primera generación en el test nuevo.

## Capacidades

- Generación de texto en portugués (pt-BR) sobre contextos cortos (hasta 1.024 tokens).
- Diálogos controlados con referencia: 552/590 turnos con igualdad exacta en el test nuevo.
- Respuestas fundamentadas en contextos controlados: 647/708 en el test nuevo.
- Marcadores de cita estructurales: 561/590 en el test nuevo (la estructura no implica sustento semántico).
- Tareas de instrucciones y documentos de carácter autoral o sintético.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: limitadas al portugués; no hay evidencia de otros idiomas.
- Modo de razonamiento explícito, visión o audio: no disponible.
- Generación general con fuentes en la API: reprobada según la model card (dos respuestas incoherentes).

## Casos de uso

- Evaluación de arquitecturas propias en C11: el modelo sirve como banco de pruebas para validar transformers causales de muy bajo parámetro con cuantización int8 por fila y activaciones float32, midiendo pérdida y precisión en tareas sintéticas.
- Investigación sobre interpolación de pesos: el flujo documentado (interpolar 12,5% de una referencia y 87,5% de un pulido, congelar el candidato en dev antes de test) es reproducible y útil para estudiar cómo afecta la mezcla de checkpoints a tareas nuevas.
- Experimentos de tokenización BPE en portugués: con vocabulario de 512 tokens y corpus pt-BR, permite analizar el compromiso entre tamaño de vocabulario, contexto de 1.024 tokens y calidad en dominios cerrados.
- Docencia y prototipado de bajo coste: al ocupar 210.956 bytes por perfil, se puede ejecutar en CPU y en cualquier GPU consumer para demostrar conceptos de atención multihead, RMSNorm y cuantización int8.
- Evaluación de pipelines de importación automática: la documentación reporta 39/40 contratos y 27/27 aceptes correctos tras corregir una fixture y la política de consulta, lo que lo convierte en un caso de estudio de regresión en flujos de importación.
- Análisis de propagación de errores en diálogo multi-turno: el test nuevo con histórico propio (541/590 frente a 552/590 con referencia) permite estudiar cómo se acumulan los errores en conversaciones controladas.
- Verificación de marcadores de cita: los 561/590 en marcadores estructurales sirven para investigar la diferencia entre corrección formal de citas y sustento semántico real.

## Benchmarks y rendimiento

| Ensayo | Resultado | Interpretación |
|---|---:|---|
| Test nuevo, turnos con referencia | 552/590 | Igualdad exacta en diálogos controlados |
| Test nuevo, turnos con histórico propio | 541/590 | Incluye propagación de errores |
| Test nuevo, respuestas fundamentadas | 647/708 | Contextos controlados; no prueba uso general |
| Test nuevo, marcadores de cita | 561/590 | Estructura no comprueba sustento semántico |
| Regresión antigua, documentos | 392/400 | Reserva ya expuesta |
| Regresión QA repetidas | 95/100 | Sin independencia nueva |
| Regresión QA geográficos antes reservados | 28/30 | Código IBGE en la pregunta; conjunto ahora expuesto |
| Pesos estándar en el legado | 92/121 | Mide el perfil 0.1.0 preservado |

Precisión de los aceptes: 91,38%; cobertura y rechazo correcto: 100% según detector textual y etiquetas declaradas (no son probabilidades de verdad). En el piloto estructurado de condiciones v0.2.1-conditions.1 se reportan 66/72 contratos completos y 50/52 aceptes correctos (dos aceptes incorrectos y tres incertidumbres), con evaluación automatizada preliminar y revisión pendiente. En la preparación documental v0.2.1-import.1 se indica que la importación automática sigue reprobada: ocho de nueve unidades válidas en la última receta y ninguno de los cuatro lotes de evaluación publicado.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 MB para los pesos de un perfil (210.956 bytes en 0.1.3/0.2.0), más la caché KV en float32 para 1.024 tokens y las activaciones; en la práctica cabe en cualquier dispositivo.
- GPU recomendadas: no se requieren GPU; el modelo está pensado para ejecutarse en CPU con la implementación C11 propia. Cualquier GPU consumer (por ejemplo, RTX 4090) es sobrada y no aporta ventaja medible.
- Cabe en GPU consumer: sí, en todas; también en CPU y en entornos embebidos.
- Opciones de despliegue: ejecución con la implementación Tiquim en C11 descrita en la documentación del repositorio. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, y el formato `.tqm` es propio.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---:|---:|---|---|---|
| Tiquim 0.2.0 | 197.056 | 1.024 tokens | MIT | Hugging Face (repo propio, formato `.tqm`) | Experimental, portugués, generación general reprobada |
| Tiquim 0.1.3 | 197.056 | 1.024 tokens | MIT | Hugging Face (referencia) | Misma arquitectura, usado como base de interpolación |
| Tiquim 0.1.0 | 114.816 | 128 símbolos | MIT | Hugging Face (perfil histórico) | Vocabulario legado de 123 símbolos |
| Alternativas de la misma categoría | No disponible | No disponible | No disponible | No disponible | No se han identificado modelos comparables en la información proporcionada |

## Limitaciones y advertencias

- Generación general con fuentes en la API reprobada explícitamente por el autor: produjo dos respuestas incoherentes incluso con citas existentes.
- Calidad general reprobada y revisión humana pendiente según la model card; no debe usarse en producción sin validación adicional.
- Contexto muy limitado (1.024 tokens en los perfiles 0.1.3 y 0.2.0; 128 símbolos en 0.1.0), insuficiente para documentos largos o conversaciones extensas.
- Corpus mayoritariamente autoral y sintético: las variantes de pocos proyectos no equivalen a miles de hechos independientes, lo que limita la generalización.
- Los resultados de test nuevo se obtuvieron en contextos controlados y no prueban uso general ni sustentación semántica de las citas.
- Riesgo de alucinación: no hay medición independiente de alucinación; los marcadores de cita correctos no garantizan que el contenido citado sea correcto.
- Sesgos conocidos: no disponible.
- Idiomas: solo portugués (pt-BR); no hay evidencia de capacidades en otros idiomas.
- Licencia MIT: permite uso comercial, pero el estado experimental y la reprobación de generación general desaconsejan su empleo en entornos productivos.
- Formato de pesos propio (`.tqm`): no es compatible con ecosistemas estándar (safetensors, GGUF), lo que exige usar la implementación C11 del autor.
- La importación automática sigue reprobada (ocho de nueve unidades válidas; ninguno de los cuatro lotes de evaluación publicado).
- Las etiquetas y publicaciones históricas del repositorio se conservan, pero no equivalen a cualificación del flujo actual.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/EikESousA/tiquim
- Dataset: https://huggingface.co/datasets/EikESousA/tiquim-dados
- Documentación de la familia nativa (ensaio 53): native-family-extract-53/README.md (ruta relativa dentro del repositorio)
- Guía completa (ensaio 53): guide-native-family-53/README.md
- Familia nativa (ensaios 51-52): native-family-names-52/README.md
- Tentativas y reprobación 51: native-family-copy-51/README.md
- Guía completa (ensaios 51-52): guide-native-family-52/README.md
- Familia Tiquim con pesos propios, piloto 50: native-family-50/README.md
- Guía actualizada, piloto 50: guide-native-family-50/README.md
- Guía completa de procesos (15/12/2026): guide-processes-20261215/README.md
- Ficha y resultados de importación (v0.2.1-import.1): import-49/README.md
- Manifiesto de importación: import-49/manifest.json
- Ficha de condiciones (v0.2.1-conditions.1): conditions-47/README.md
- Manifiesto SHA-256 de condiciones: conditions-47/manifest.json
