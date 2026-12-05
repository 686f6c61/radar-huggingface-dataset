# MudraForge/law2code-MuStage-Parser-F1

## Resumen

MudraForge NeuSym MuStage Parser F1 es un modelo de etiquetado de tokens (token-classification) disenado especificamente para el analisis estructural de estatutos legales corporativos, comerciales y financieros. Lo desarrolla MudraForge y forma parte de una arquitectura neuro-simbolica denominada NeuSym, cuyo objetivo es convertir lenguaje legal en representaciones formales verificables (por ejemplo, DSL Catala o restricciones SMT) sin introducir la estocasticidad propia de los modelos generativos.

La propuesta tecnica es inusual: en lugar de un unico cabezal de clasificacion, el sistema reparte la tarea entre tres micro-especialistas (etiquetas mu1, mu2, mu3) que suman menos de 820.000 parametros en total. Cada especialista implementa un Concept Bottleneck Model basado en prototipos (Proto-CBM) que proyecta los tokens en subespacios metricos de 32 dimensiones, lo que permite auditar la decision comparando con prototipos positivos y negativos aprendidos.

El modelo es relevante ahora porque aborda un problema concreto del sector legal-financiero: la extraccion determinista de cantidades, referencias cruzadas y operadores deonticos (shall, may, unless) con fines de cumplimiento normativo. Su huella es minima (unos 6,5 MB de pesos binarios y menos de 180 MB de VRAM), lo que lo hace desplegable en entornos con recursos muy limitados y con requisitos de reproducibilidad estrictos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Neuro-simbolica: ensemble de tres micro-especialistas Proto-CBM (Concept Bottleneck Model basado en prototipos) con compilacion simbolica determinista |
| Parametros totales | Menos de 820.000 (817K segun la model card) |
| Parametros activos | No aplica (no es MoE; los tres especialistas se ejecutan en secuencia) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en formato .pt de PyTorch; tamano binario de 6,5 MB) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (.pt): stage1_micro_qty_term_pure_v1.pt, stage1_micro_xref_pure_v1.pt, stage1_micro_op_pure_v1.pt |

## Arquitectura y entrenamiento

La arquitectura NeuSym separa la percepcion neural de la compilacion simbolica. En la fase neural, cada especialista proyecta tokens candidatos y ventanas de contexto en subespacios metricos L2-normalizados de 32 dimensiones, donde la decision se toma por similitud geometrica con prototipos positivos (M YES) y negativos (M NO), incluyendo prototipos dificiles de casi-fallo. En la fase simbolica, las representaciones candidatas se fundamentan, arbitran y transforman en nodos AST tipados mediante invariantes de frontera y protocolos de consenso en dos fases. El diseno declara explicitamente cero expresiones regulares y cero diccionarios de clases abiertas codificados a mano.

Los tres micro-especialistas cubren el ciclo de analisis estatutario: S1A-M1 extrae cantidades monetarias, tasas, fechas, duraciones, recuentos y terminos definidos; S1A-M2 reconoce referencias cruzadas legislativas multinivel (secciones, subsecciones, clausulas, provisos, anexos); y S1A-M3 identifica 18 codigos de operador normativo, distinguiendo obligaciones (shall, must) de autorizaciones (may) y detectando comparadores relacionales y puntos de excepcion (unless, provided that).

No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La model card no detalla el corpus utilizado mas alla de mencionar estatutos como Companies Act, Banking Regulation Act, IBC, regulaciones SEBI y el Internal Revenue Code de EE. UU.

## Capacidades

- Etiquetado de tokens para extraccion de entidades legales: cantidades monetarias (MONEY), tasas y porcentajes (RATE), fechas (DATE), duraciones (DURATION), recuentos (COUNT) y terminos definidos (DEFINED_TERM).
- Reconocimiento de referencias cruzadas legislativas (XREF) entre secciones, subsecciones, clausulas, provisos, anexos y reglas administrativas secundarias, sin gazetteers predefinidos.
- Clasificacion de operadores deonticos y modales (OP) en 18 codigos canonicos, incluyendo obligacion, permiso, excepcion y comparadores de umbral.
- Salida interpretable y auditable: cada decision expone el identificador del prototipo ganador y el margen de similitud.
- Determinismo completo: misma entrada produce misma salida, sin muestreo estocastico.
- Latencia declarada de 124 ms a nivel neural y 338,4 ms de extremo a extremo por provision.
- Capacidad de alimentar pipelines de compilacion simbolica (AST tipados, DSL Catala, solvers SMT).
- No soporta tool calling, agentes, vision, audio ni modo de razonamiento extendido; es un modelo de etiquetado puro.
- Multilingue: no; solo ingles.

## Casos de uso

- Cumplimiento normativo automatizado: el modelo extrae umbrales monetarios y plazos de cumplimiento de estatutos financieros (por ejemplo, limites de capital o plazos de presentacion) y los entrega como entidades tipadas a un motor de reglas, evitando la variabilidad de un LLM generativo.
- Conversion de legislacion a codigo ejecutable: las salidas de los tres especialistas se compilan en nodos AST que alimentan generadores de DSL Catala o restricciones SMT, permitiendo verificar formalmente la logica de una clausula antes de desplegarla.
- Auditoria de contratos y clausulas: dado que cada etiqueta viene acompanada del prototipo ganador y su margen de similitud, un revisor legal puede trazar por que el sistema marco un termino como obligacion o excepcion, lo que facilita la revision humana en entornos regulados.
- Analisis de referencias cruzadas en corpus legislativos: el especialista S1A-M2 resuelve citas jerarquicas entre secciones y anexos sin necesidad de diccionarios de titulos, util para construir grafos de dependencias normativas en bases de conocimiento legal.
- Extraccion de terminos definidos para glosarios y ontologias: S1A-M1 identifica definiciones estatutarias especificas de jurisdiccion, que pueden volcarse a un glosario estructurado o a una ontologia de dominio financiero.
- Despliegue en entornos con recursos restringidos: con menos de 180 MB de VRAM y 6,5 MB de pesos, el modelo puede ejecutarse en contenedores ligeros o en el borde de la infraestructura, dentro de pipelines de CI/CD que validen documentos legales en cada commit.
- Preprocesamiento para modelos mayores: sus etiquetas deterministas pueden servir como capa de grounding previa a un LLM, reduciendo alucinaciones en tareas posteriores de resumen o generacion de clausulas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente aporta metricas de latencia y huella: 124,0 ms de inferencia neural, 338,4 ms de extremo a extremo, 817K parametros, 6,5 MB de binario y menos de 180 MB de VRAM. No se ofrecen valores de F1, precision o recall sobre conjuntos de evaluacion legal.

## Requisitos de hardware

- VRAM estimada: menos de 180 MB segun la model card, lo que incluye los tres especialistas.
- GPU recomendadas: cualquier GPU moderna es suficiente; el modelo cabe holgadamente en tarjetas de consumo como RTX 3060, RTX 4060 o superiores, e incluso en CPU para inferencia por lotes.
- Cabe en GPU de consumo: si, con amplio margen; el cuello de botella no sera la memoria sino la orquestacion del pipeline neuro-simbolico.
- Opciones de despliegue: al ser pesos PyTorch (.pt) con arquitectura propia, no es compatible directamente con vLLM, llama.cpp, Ollama ni TGI; requiere el codigo de inferencia de MudraForge. Es posible servirlo con TorchServe o un wrapper FastAPI propio.
- Latencia y throughput: 124 ms neurales y 338,4 ms de extremo a extremo por provision segun el autor; el throughput no se especifica.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MudraForge NeuSym MuStage Parser F1 | 817K | No disponible | Token-classification neuro-simbolica con Proto-CBM | Apache 2.0 | Hugging Face |
| LegalBERT | 110M | 512 tokens (BERT base) | Transformer encoder para dominio legal | Apache 2.0 (variantes) | Hugging Face |
| RoBERTa-base (fine-tuned legal) | 125M | 512 tokens | Sequence labeling clasico | MIT | Hugging Face |
| GPT-4 / LLaMA (generativos) | 7B-70B+ | Variable | Generacion autoregresiva | Propietaria / variable | APIs o pesos abiertos |

Frente a LegalBERT o RoBERTa, el modelo de MudraForge es dos ordenes de magnitud mas pequeno y declara determinismo e interpretabilidad por prototipos, aunque no se han publicado metricas comparativas de F1 que permitan validar la superioridad en extraccion. Frente a los modelos generativos, la diferencia clave es la ausencia de alucinacion estocastica, a costa de una cobertura funcional mucho mas estrecha (solo etiquetado de entidades legales en ingles).

## Limitaciones y advertencias

- Cobertura limitada: solo etiqueta entidades de tres categorias (cantidades/terminos, referencias cruzadas y operadores); no genera texto ni razona sobre el contenido.
- Idioma unico: solo ingles; no se ha validado para legislacion en castellano ni en otras jurisdicciones no anglosajonas.
- Ausencia de benchmarks publicos: no hay metricas de F1, precision o recall que permitan estimar el rendimiento real en produccion.
- Riesgo de sesgo jurisdiccional: el entrenamiento parece centrado en estatutos de India (Companies Act, IBC, SEBI) y EE. UU. (IRC), por lo que su comportamiento en otras tradiciones juridicas es incierto.
- Dependencia del pipeline propietario: los pesos .pt no son compatibles con runtimes estandar; requiere el codigo de orquestacion de MudraForge, lo que puede complicar la portabilidad y el mantenimiento a largo plazo.
- Riesgo de alucinacion bajo pero no nulo en la fase simbolica: los protocolos de consenso y las invariantes de frontera pueden fallar en estructuras estatutarias atipicas no vistas en entrenamiento.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones de los datos de entrenamiento originales, no detalladas en la model card.
- Fecha de creacion futura en los metadatos (2026-11-28): conviene verificar la procedencia y el estado de mantenimiento del repositorio antes de adoptarlo en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/MudraForge/law2code-MuStage-Parser-F1
- Model card del autor: incluida en la pagina de Hugging Face arriba enlazada
- Paper, blog, repositorio o demo adicionales: no disponibles en la informacion proporcionada
