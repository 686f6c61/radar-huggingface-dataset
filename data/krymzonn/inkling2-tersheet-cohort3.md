# krymzonn/inkling2-tersheet-cohort3

## Resumen
`krymzonn/inkling2-tersheet-cohort3` es un adaptador LoRA sin fusionar (unmerged) entrenado sobre la revisión `fcd43a42` de `thinkingmachines/Inkling-2-Mini`, un modelo post-entrenado de Inkling-2-Mini. Lo desarrolla el usuario krymzonn en el marco de la competición "White Circle Halo Competition" (equipo `ft-inkling`). Su propósito es muy específico: a partir de un artículo en inglés, el modelo redacta un esquema editable en formato Kospec (`kos`) y a continuación genera código fuente Typst (`typst`) que el renderizador Halo compila a un PDF A4 de una sola página con maquetación verificada (mástil, estructura, gráficos opcionales en SVG y comprobaciones de layout).

La relevancia es acotada pero clara: el modelo base no conseguía producir ni una sola página "Gold" (que supera todas las comprobaciones de layout) en el conjunto de evaluación Eval-48, mientras que el adaptador alcanzó una media de 22,33 páginas Gold por ejecución de 48 artículos, con 38/48 artículos llegando a Gold en al menos uno de tres intentos. El coste de esa especialización es notable: el uso correcto de herramientas (tool calling) cayó del 90,0 % al 56,7 %, y el rendimiento en habilidades generales se degradó ligeramente. No se dispone de datos de arquitectura, tamaño de parámetros ni longitud de contexto del modelo base en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (adaptador LoRA sobre `thinkingmachines/Inkling-2-Mini`; arquitectura del base no disponible) |
| Parametros totales | no disponible (el repo pesa 0,1 GB y contiene solo el adaptador, sin pesos base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la evaluación usó artículos recortados a 8.500 tokens para encajar) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`adapter_model.safetensors`), más `router_design.json` (schema 5) y `adapter_config.json` |
| Modelo base | `thinkingmachines/Inkling-2-Mini`, revisión `fcd43a4241eb71e9f56f5f4d4bb125438cc613d9` |
| Tipo de adaptador | LoRA con etapa DPO (`cohort3-v5-dpo-stage2-v1`, época 2 = guardado final) |
| Pipeline | no disponible |

## Arquitectura y entrenamiento
No se detalla la arquitectura interna del modelo base en la información disponible. El artefacto publicado es un adaptador LoRA sin fusionar que se carga sobre la revisión fija `fcd43a42` de Inkling-2-Mini y requiere el tokenizer de esa misma revisión. El entrenamiento consistió en una etapa LoRA seguida de una etapa DPO (Direct Preference Optimization), según la etiqueta `cohort3-v5-dpo-stage2-v1`; el guardado final coincide con la época 2 de esa segunda etapa.

La tarea de entrenamiento es de formato estructurado en dos fases: el modelo emite primero un esquema Kospec (`kos`) que puede incluir datos de gráficos opcionales, y después código Typst (`typst`). El renderizador Halo convierte los datos de gráficos en SVG, compila el PDF y valida el layout. Los datos de entrenamiento provienen del conjunto `krymzonn/inkling2-tersheet-cohort3-data` (Cohort-3). La evaluación se hizo sobre Eval-48 (24 artículos cortos y 24 largos de Wikipedia, congelados antes del entrenamiento, cuatro de ellos recortados en líneas completas para ajustarse a 8.500 tokens) y sobre Showcase-16, seleccionado después del entrenamiento. No se especifican el número de tokens de entrenamiento, la composición del dataset ni hiperparámetros del LoRA.

## Capacidades
- Generación de esquemas estructurados en formato Kospec (`kos`) a partir de texto en inglés.
- Generación de código Typst (`typst`) para maquetación de documentos A4 de una página.
- Uso del formato opcional de gráficos: el adaptador produjo 37 PDF ilustrados en 48 intentos (24 líneas de tiempo, 9 gráficos de barras y 4 diagramas de flujo), frente a 0 PDF válidos con `figure.svg` en el modelo base.
- Cumplimiento de restricciones de layout: sin avisos en compilación de una sola página (84/144 intentos frente a 24/144 del base) y páginas Gold (67/144 frente a 0/144).
- Capacidad multilingüe: no disponible; solo se declara inglés.
- Tool calling / function calling: degradado respecto al base (56,7 % frente a 90,0 % de aciertos en 150 intentos; 85 frente a 135).
- Razonamiento multi-paso y agentes: no recomendado; la model card advierte explícitamente contra su uso en agentes que requieran llamadas a herramientas exactas.
- Habilidades generales (conocimiento, matemáticas, seguimiento de instrucciones): 360/450 frente a 370/450 del base, con caída superior a 5 puntos porcentuales en matemáticas en la semilla 73.
- Modo de razonamiento explícito, visión o audio: no disponible.

## Casos de uso
- Generación automática de hojas informativas A4 desde artículos de Wikipedia o prensa en inglés: el modelo emite el esquema Kospec y el Typst que Halo compila a PDF de una página; es el caso de uso para el que fue entrenado y donde muestra una mejora medible (22,33 páginas Gold por ejecución frente a 0 del base).
- Creación de resúmenes ilustrados con líneas de tiempo o gráficos de barras: el adaptador genera datos de gráficos opcionales que Halo convierte a SVG; 59 de las 67 páginas Gold contenían un gráfico visible.
- Prototipado de plantillas editoriales en Typst: útil para generar borradores compilables que un diseñador revisa y edita, ya que el código Typst es texto editable y no una imagen.
- Pipelines de documentación interna con revisión humana obligatoria: el modelo sirve para producir borradores de fichas de una página a partir de fuentes textuales, siempre que un editor verifique nombres, cantidades y calificativos antes de publicar.
- Evaluación comparativa de adaptadores LoRA en tareas de formato estructurado: el repositorio incluye el conjunto de datos, los scripts de evaluación y los resultados por semilla, lo que permite reproducir el protocolo Eval-48 con tres semillas (17, 42 y 73).
- Generación de material didáctico breve a partir de textos largos: los artículos de hasta 8.500 tokens se procesan en una sola pasada y producen una hoja con estructura, mástil y, opcionalmente, gráficos.
- No es adecuado para agentes autónomos con llamadas a herramientas exactas: la tasa de acierto en herramientas cae al 56,7 %, por debajo del umbral interno del 5 % de degradación que el propio autor marca como límite.

## Benchmarks y rendimiento

Resultados en Eval-48 (48 artículos de Wikipedia; media de tres semillas, 17, 42 y 73). "Gold" exige página única sin avisos y sin hallazgos en estructura, mástil y gráficos; "Silver+" exige compilación de una página sin avisos; "Bronze+" exige PDF A4 válido aunque desborde.

| Métrica (media de 3 semillas) | Stock Mini | ters-5Pd2 |
|---|---:|---:|
| Gold /48 | 0 | 22,33 |
| Silver+ /48 | 8 | 28 |
| Bronze+ /48 | 8 | 32,33 |
| Sheet /100 | 8,13 | 53,54 |
| Retention /200 | 168,33 | 148,33 |
| Tools /50 | 45 | 28,33 |

Desglose por semilla:

| Métrica | Semilla 17 | Semilla 42 | Semilla 73 |
|---|---:|---:|---:|
| Gold (base → adaptador) | 0 → 21 | 0 → 23 | 0 → 23 |
| Silver+ (base → adaptador) | 9 → 27 | 7 → 30 | 8 → 27 |
| Bronze+ (base → adaptador) | 9 → 32 | 7 → 33 | 8 → 32 |
| Sheet /100 (base → adaptador) | 9,17 → 51,72 | 7,03 → 55,89 | 8,18 → 53,02 |
| Retention /200 (base → adaptador) | 168 → 149 | 170 → 148 | 167 → 148 |
| Tools /50 (base → adaptador) | 45 → 28 | 47 → 28 | 43 → 29 |

Otros datos publicados:
- En 144 intentos por modelo, las páginas únicas sin avisos pasaron de 24 a 84 y las Gold de 0 a 67; 59 de esas 67 Gold incluían un gráfico visible y los 38 artículos que alcanzaron Gold tuvieron al menos un borrador Gold ilustrado.
- Fidelidad a la fuente: solo 36/67 borradores Gold no tenían alertas, cubriendo 26/48 artículos. Un borrador Gold sin alertas (*Diego Biseswar*, semilla 42) convirtió "30 league matches" en el esquema en "30 league goals" en el PDF.
- Uso de `figure.svg`: el base lo referenció en 67 completaciones sin producir ningún PDF válido (54 sin Typst extraíble, 13 con errores de compilación); el adaptador lo referenció en 125 completaciones y produjo 84 PDF ilustrados válidos. 26 de los 47 fallos del adaptador reportaron `figure.svg` ausente.
- Showcase-16 (48 intentos): 37 PDF ilustrados, 27 Gold, 16 de ellos sin alertas; tres gráficos aparecieron después de la primera página.
- Habilidades generales: 370 → 360 sobre 450 en conocimiento, matemáticas y seguimiento de instrucciones combinados; en herramientas, 135 → 85 sobre 150, con 50 de las 60 pérdidas netas atribuidas a tool use. En 30 de las 65 fallos de herramientas, las llamadas y argumentos correctos iban precedidos de una introducción visible, lo que el evaluador prohíbe.

## Requisitos de hardware
- VRAM estimada: no disponible. El repositorio ocupa 0,1 GB y solo contiene el adaptador; el consumo depende íntegramente de los pesos base de `thinkingmachines/Inkling-2-Mini`, cuyo tamaño no se especifica.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no se puede usar carga PEFT genérica; la model card indica explícitamente que hay que emplear el cargador Halo de la entrega, porque `router_design.json` (schema 5) vincula la revisión base, los pesos, la configuración y los controles de bucle. Los tres ficheros raíz (`adapter_model.safetensors`, `router_design.json`, `adapter_config.json`) deben mantenerse juntos. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.
- Integridad de los ficheros: SHA-256 publicado para `adapter_model.safetensors` (`4967b6d7949f18f26c236261622da7cdf871899c729d9e4c1513d18f14a71439`), `router_design.json` (`7c6faa00c50a5f0dd161ef15f47e033391525e49a8870eeb8bf24ffc1eab0f72`) y `adapter_config.json` (`609373cf536579305c7f5da27e461c04e0e2c9f5e9375c5751cede2cef11d818`).

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Gold /48 (media) | Tools /50 (media) | Licencia | Disponibilidad |
|---|---|---|---:|---:|---:|---|---|
| Stock Inkling-2-Mini (`fcd43a42`) | Base post-entrenado | no disponible | no disponible | 0 | 45 | no disponible | Hugging Face |
| `krymzonn/inkling2-tersheet-cohort3` (ters-5Pd2) | Adaptador LoRA + DPO | no disponible | no disponible | 22,33 | 28,33 | Apache 2.0 | Hugging Face |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

La única comparación con datos es frente al modelo base, que es el mismo modelo sin el adaptador. No hay información sobre otros adaptadores o modelos comparables de la competición.

## Limitaciones y advertencias
- Sesgos y fidelidad: solo 36 de 67 borradores Gold no tenían alertas de la comprobación de fidelidad a la fuente (26 de 48 artículos). Se detectaron hechos no respaldados, asociaciones erróneas, calificativos perdidos y afirmaciones fuera de la fuente. Un borrador Gold sin alertas cambió "30 league matches" por "30 league goals". La model card recomienda usar el modelo con la fuente abierta y verificar nombres, cantidades, calificativos y gráficos antes de imprimir.
- Alucinación: incluso una página Gold puede ser incorrecta; el criterio Gold solo valida el layout, no el contenido.
- Tool calling degradado: los aciertos en herramientas caen del 90,0 % al 56,7 % (45 → 28,33 sobre 50). La model card desaconseja explícitamente el adaptador para agentes que exijan llamadas a herramientas exactas.
- Degradación de habilidades generales: conocimiento, matemáticas y seguimiento de instrucciones bajan de 370 a 360 sobre 450; matemáticas cae más de 5 puntos porcentuales en la semilla 73.
- Idioma y dominio: solo inglés y solo artículos de Wikipedia con la plantilla de la competición. Los propios autores indican que los resultados no establecen rendimiento fuera del inglés de Wikipedia ni de esa plantilla.
- Contexto: los artículos de evaluación se recortaron a 8.500 tokens; no se especifica la ventana real del modelo base.
- Licencia: Apache 2.0 para el adaptador, pero el uso comercial depende también de la licencia del modelo base, que no está disponible en la información proporcionada.
- Carga: no es un modelo autónomo; requiere los pesos base en la revisión exacta `fcd43a42` y el cargador Halo. La carga PEFT genérica no está soportada según la model card.
- Fallos de formato persistentes: 26 de los 47 fallos del adaptador reportaron `figure.svg` ausente, a veces junto a otros errores.
- Evaluación: la semilla 42 se usó para seleccionar el checkpoint, por lo que las semillas 17 y 73 son las únicas estrictamente fuera de selección (Gold 0 → 44/96 en esas dos).
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; creado el 2026-12-12 y actualizado el 2026-12-14.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/krymzonn/inkling2-tersheet-cohort3
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini/tree/fcd43a4241eb71e9f56f5f4d4bb125438cc613d9
- Conjunto de datos Cohort-3: https://huggingface.co/datasets/krymzonn/inkling2-tersheet-cohort3-data
- Memoria del proyecto: https://krymzonn-tersheet.static.hf.space/
- Código y receta de Halo: https://github.com/krymzonn/halo/tree/work
- Explorador de enrutamiento Filaments: https://tersheet-filaments.lovable.app/
- Código del explorador Filaments: https://github.com/krymzonn/tersheet-filament-hub
- Publicación en X: https://x.com/scalinghorizon/status/2132360763125662107
