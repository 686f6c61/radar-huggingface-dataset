# KOHENOOR-AI/kai-lite1

## Resumen

KAIPAL Lite (identificador en Hugging Face: KOHENOOR-AI/kai-lite1) es un modelo de generación de texto desarrollado por Kohenoor Technologies, orientado específicamente a asesoramiento empresarial y financiero del día a día: precios, tesorería, clientes, proveedores, márgenes, punto de equilibrio y redacción comercial cotidiana. Se distribuye con pesos en formato GGUF y está pensado para ejecutarse en local, tanto con Ollama como en equipos de consumo, lo que lo convierte en una opción de despliegue privado y sin conexión.

El modelo se presenta como una variante ligera (lite) de la familia KAI Pocket Assistant: según la model card, cuenta con aproximadamente 2.000 millones de parámetros activos, aunque los metadatos del Hub registran 4.628.569.635 parámetros totales en los pesos, lo que sugiere una arquitectura con activación parcial. La ventana de contexto configurada en el Modelfile es de 16.000 tokens, con temperatura recomendada de 0,15. El repositorio ocupa 3,4 GB y el modelo está etiquetado como compatible con endpoints y conversacional.

Su relevancia actual radica en la combinación de licencia Apache 2.0, ejecución offline con requisitos de memoria modestos (unos 4 GB según el autor) y un enfoque vertical muy acotado a negocios y finanzas, lo que facilita su evaluación como asistente especializado en entornos con restricciones de privacidad. No obstante, el proyecto es muy reciente, con escasa tracción pública (30 descargas y 1 like en el momento de la consulta) y sin resultados de benchmarks publicados en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible de forma explícita; los metadatos indican ~4,63 mil millones de parámetros totales y la model card menciona ~2 mil millones de parámetros activos, compatible con un diseño de activación parcial (MoE o similar) no confirmado |
| Parametros totales | 4.628.569.635 (según metadatos del Hub) |
| Parametros activos | Aproximadamente 2.000 millones (según la model card) |
| Longitud de contexto | 16K tokens (configurado en el Modelfile) |
| Tipos de cuantizacion | No disponible; se distribuye en formato GGUF (cuantización concreta no especificada) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0, con términos adicionales propios de Kohenoor Technologies para los productos KAI |
| Formato de pesos | GGUF (incluye Modelfile para Ollama) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna más allá de la indicación de que el modelo tiene unos 4,63 mil millones de parámetros totales y aproximadamente 2 mil millones activos, lo que apunta a un esquema de activación dispersa tipo MoE, aunque el autor no lo confirma explícitamente. Tampoco se especifican el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron etapas de RLHF, DPO u otras técnicas de alineación. La model card únicamente describe el comportamiento esperado: respuestas directas orientadas a negocio, con cálculo aritmético paso a paso antes de concluir, y ajustes de inferencia de temperatura 0,15 y contexto de 16K en el Modelfile.

Como innovación operativa destacable, el autor insiste en ejecutar con el modo de razonamiento desactivado (parámetro `--think=false` en Ollama), lo que implica que el modelo incorpora de serie un modo de pensamiento opcional con etiquetas think que no está recomendado para el uso previsto. El modelo se publica con pesos GGUF listos para Ollama 0.30.9 o superior, un archivo Modelfile, un CHECKSUM.txt con la verificación SHA-256 y un NOTICE que indica modificaciones respecto de los pesos originales.

## Capacidades

- Generación de texto conversacional en inglés orientada a asesoramiento empresarial y financiero.
- Cálculo aritmético paso a paso con las cifras aportadas por el usuario: márgenes, punto de equilibrio, flujo de caja, costes y operaciones similares.
- Redacción comercial cotidiana: mensajes a clientes y proveedores, respuestas a reclamaciones, planes y presupuestos.
- Explicación de conceptos financieros: márgenes, break-even, cash flow, notas de crédito, cartas de crédito.
- Asesoramiento sobre mercado, precios, posicionamiento, clientes y competencia.
- Desarrollo personal profesional: disciplina, foco, comunicación, negociación y carrera.
- Modo de razonamiento opcional mediante etiquetas think, desaconsejado por el autor para el uso previsto.
- No se indica soporte de tool calling, function calling, visión, audio ni ejecución de agentes multi-paso.
- Solo texto: el autor indica explícitamente que el modelo no lee imágenes ni grabaciones.
- Modelo de un solo idioma (inglés).

## Casos de uso

- Asesoramiento de precios para pymes: el propietario introduce costes unitarios, volumen esperado y margen objetivo, y el modelo calcula el precio de venta línea a línea y comenta el posicionamiento frente a la competencia.
- Gestión de tesorería y flujo de caja: a partir de cobros, pagos y plazos de proveedores, el modelo elabora una previsión mensual explicada paso a paso, útil para pequeñas empresas que no emplean software financiero.
- Redacción de comunicaciones comerciales: generación de respuestas a reclamaciones de clientes, cartas a proveedores y presupuestos con la estructura y el tono adecuados, en local y sin enviar datos sensibles a servicios en la nube.
- Formación y explicación financiera para estudiantes: el modelo explica conceptos como punto de equilibrio, notas de crédito o cartas de crédito con ejemplos numéricos resueltos, adecuado para autoformación offline.
- Apoyo a la decisión en contratación y crecimiento: análisis cualitativo de escenarios (cuándo contratar, cómo escalar operaciones) con el cálculo de costes asociados introducido por el usuario.
- Asistente privado en dispositivos con recursos limitados: según la model card, funciona en teléfonos con 8 GB de RAM (con el modo de razonamiento desactivado) y en ordenadores desde 12 GB de RAM, lo que permite asistencia financiera sin conexión en entornos con requisitos de privacidad.
- Evaluación y desarrollo de asistentes verticales: al publicarse bajo Apache 2.0 con pesos GGUF, sirve como base para experimentar con ajustes específicos de dominio financiero en proyectos internos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Memoria estimada: aproximadamente 4 GB según la model card para la ejecución en formato GGUF cuantizado.
- Teléfonos: viable con 8 GB de RAM, siempre que el modo de razonamiento esté desactivado (`--think=false`).
- Ordenadores: mínimo 12 GB de RAM, 16 GB recomendados por el autor para dejar margen al sistema y otras aplicaciones.
- GPU recomendadas: no disponibles en la información proporcionada; el autor enfatiza la ejecución en CPU/RAM local mediante Ollama.
- Compatibilidad con GPU de consumo: no se especifica; dado el tamaño del repositorio (3,4 GB) y los ~4 GB de memoria indicados, una GPU de consumo con 8-12 GB de VRAM sería teóricamente suficiente, pero no está confirmado por el autor.
- Opciones de despliegue: Ollama 0.30.9 o superior (registro `kohenoor/kai-lite1`), creación local con el Modelfile incluido; también aparece etiquetado como compatible con endpoints. No se mencionan vLLM, llama.cpp directo ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks del modelo ni de comparativas publicadas por el autor, por lo que la comparación se limita a características estructurales con alternativas ligeras de propósito general ampliamente conocidas.

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| KAIPAL Lite (kai-lite1) | ~4,63B totales / ~2B activos (según autor) | 16K | Negocios y finanzas en inglés | Apache 2.0 + términos propios | GGUF, Ollama, Hugging Face |
| Llama 3.2 3B Instruct | 3B | 128K | Propósito general multilingüe | Licencia comunitaria Llama | Pesos, GGUF, Ollama, vLLM |
| Qwen2.5 3B Instruct | 3B | 32K | Propósito general multilingüe | Apache 2.0 (variantes) | Pesos, GGUF, Ollama, vLLM |
| Gemma 2 2B | 2B | 8K | Propósito general | Términos Gemma | Pesos, GGUF, Ollama |

Las cifras de los modelos comparables pueden variar según la variante y la cuantización; esta tabla no incorpora rendimiento comparado porque no hay benchmarks publicados de KAIPAL Lite en la información disponible.

## Limitaciones y advertencias

- El autor declara explícitamente que el modelo no emite recomendaciones de compra, venta o mantenimiento, no predice precios, no recomienda endeudamiento con interés y no ofrece conclusiones legales, fiscales ni médicas; fuera de negocio y desarrollo personal rechaza en una línea.
- La aritmética se realiza paso a paso y, según el propio autor, acierta "bastante más a menudo de lo que falla", pero debe verificarse la conclusión contra las cifras antes de actuar; hay riesgo real de errores en cálculos financieros.
- Riesgo de alucinación en datos de mercado, normativa o cifras no aportadas por el usuario, agravado por el alcance vertical del modelo y la ausencia de benchmarks publicados.
- Modelo monolingüe en inglés: no ofrece garantías de calidad en castellano u otros idiomas.
- Contexto limitado a 16K tokens, inferior al de modelos generalistas actuales, lo que restringe el análisis de documentos extensos.
- Solo texto: no procesa imágenes, audio ni documentos escaneados.
- Licencia Apache 2.0, pero con términos propios adicionales de Kohenoor Technologies para los productos KAI; conviene revisar LICENSE y NOTICE antes de un uso comercial, y tener en cuenta que los nombres KAI, KAIPAL y KAI Pocket Assistant son marcas de Kohenoor Technologies.
- Tracción pública muy baja (30 descargas, 1 like) y ausencia de evaluaciones independientes; el proyecto se creó en octubre de 2026 y se actualizó en diciembre de 2026.
- El uso recomendado exige desactivar el modo de razonamiento (`--think=false`); activarlo puede degradar la calidad o el comportamiento esperado.
- El autor remite a un servicio de pago (KAI Premium) o a profesionales cualificados para los casos fuera de su alcance, lo que sugiere limitaciones deliberadas para el uso profesional regulado.

## Enlaces

- Hugging Face: https://huggingface.co/KOHENOOR-AI/kai-lite1
- Registro de Ollama: https://ollama.com/kohenoor/kai-lite1
- Repositorio en GitHub: https://github.com/Kohenoor-Technologies/kai-lite1
- Repositorio de investigación en Zenodo: https://zenodo.org/records/23249627
- Sitio del fabricante: https://www.kohenoor.net
