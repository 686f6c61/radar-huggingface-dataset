# ethanolivertroy/grc-inkling

## Resumen

grc-inkling es un adaptador LoRA de rango 32 sobre el modelo base thinkingmachines/Inkling-2-Mini, desarrollado por el usuario ethanolivertroy. Su proposito es mapear texto de gobernanza, riesgo y cumplimiento (GRC) a controles concretos de NIST SP 800-53 Revision 5, devolviendo siempre una respuesta en formato fijo con el identificador, titulo y familia del control. El adaptador no es un modelo autonomo: requiere cargar el modelo base y aplicar los pesos LoRA sobre el.

La version v2, publicada el 27 de noviembre de 2026, corrige los defectos metodologicos de la v1 (fuga de datos en el conjunto de evaluacion y un script de evaluacion que contaba errores del modelo base como fallos) y presenta resultados medidos sobre un conjunto de test congelado de 241 prompts: 194 aciertos exactos de identificador de control (80,5%) y 212 aciertos de familia (88,0%). El adaptador se entreno en la plataforma Tinker de Thinking Machines con fine-tuning supervisado, sin coste, sobre 2.554 ejemplos construidos exclusivamente a partir del catalogo publico OSCAL de NIST.

Es relevante porque demuestra un caso de uso muy concreto y verificable de adaptacion de un modelo pequeno a un dominio altamente regulado, con un pipeline reproducible, auditoria de datos y evaluacion honesta. La licencia Apache-2.0 y el origen de los datos (obra del gobierno de EE. UU. en dominio publico) facilitan su reutilizacion, aunque la cobertura se limita a los 300 controles base y no a las 872 mejoras de control.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rank 32, alpha 32) sobre transformer decoder-only (modelo base Inkling-2-Mini) |
| Parametros totales | No disponible (adaptador LoRA; el modelo base es "Mini", tamano no especificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 65.536 tokens (configuracion de entrenamiento en Tinker: `65536`) |
| Tipos de cuantizacion | No disponible (adaptador en safetensors; cuantizacion depende del modelo base) |
| Idiomas soportados | No disponible (datos de entrenamiento en ingles, derivados de NIST OSCAL) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`adapter_model.safetensors` + `adapter_config.json`), libreria PEFT |

## Arquitectura y entrenamiento

El artefacto es un adaptador PEFT estandar de rango 32 y alpha 32 exportado desde Tinker, pensado para aplicarse sobre thinkingmachines/Inkling-2-Mini. El autor no ha probado la carga local con `transformers` y `peft`; todas las metricas se midieron muestreando el checkpoint en la plataforma Tinker. La arquitectura subyacente del modelo base no se detalla en la informacion disponible.

El entrenamiento consistio en fine-tuning supervisado durante 4 epocas (320 pasos) con learning rate 5,4e-4 y decaimiento lineal hasta el 10%, batch de 32. El dataset son 2.554 ejemplos de chat construidos unicamente a partir del catalogo publico OSCAL SP 800-53 rev5, distribuidos en siete tareas: enunciado a control (600), guia a control (466), titulo a ID (300), ID a titulo y requisito (300), objetivo de evaluacion a control (300), revision de evidencia (299) y controles relacionados (289). El constructor del dataset falla si una frase reservada para test aparece en un prompt de entrenamiento y descarta frases de guia compartidas por mas de un control, lo que evita fugas. El checkpoint se selecciono sobre un split de desarrollo separado de 131 prompts (epoch 4: 83, 95, 98 y 100 aciertos por epoca). El conjunto de test se congelo por SHA-256 antes de puntuar y se ejecuto una sola vez. La v1 incluyo una etapa GRPO que no aporto mejoras.

## Capacidades

- Mapeo de texto a identificador de control NIST SP 800-53 rev5 con formato fijo: `AC-2 - Account Management (Access Control family, AC).`
- Generacion de titulo y requisito a partir de un identificador de control.
- Identificacion de la familia de control asociada a un identificador.
- Respuesta a partir de objetivos de evaluacion y revision de evidencia (objetos EXAMINE).
- Listado de controles relacionados segun los enlaces del propio catalogo.
- Razonamiento previo a la respuesta (el modelo base razona antes de emitir contenido final, segun la model card).
- Soporte de tool calling, agentes o vision: no disponible.
- Capacidades multilingues: no disponibles; el entrenamiento es en ingles.

## Casos de uso

- Triaje de hallazgos de escaneo: dado el texto de un hallazgo de seguridad, el adaptador propone el control NIST SP 800-53 candidato para que un analista lo confirme; el autor advierte que la precision sobre lenguaje real de politica o hallazgos no esta medida, por lo que se usa como borrador.
- Redaccion de documentacion de cumplimiento: a partir de un parrafo de guia o de un requisito, genera la referencia de control con formato consistente para incluir en un SSP o en una matriz de cumplimiento.
- Asistencia en auditoria interna: convierte objetivos de evaluacion en el control correspondiente, agilizando la preparacion de paquetes de evidencia.
- Normalizacion de taxonomias: mapea titulos o descripciones de controles de otras fuentes al identificador canonico de NIST SP 800-53 rev5.
- Formacion de equipos GRC: permite practicar el mapeo texto-control con un asistente que cita familia e identificador, util para onboarding.
- Enriquecimiento de pipelines OSCAL: integrado en un flujo que procese el catalogo, puede anotar documentos con referencias cruzadas de controles relacionados.
- Prototipado de asistentes de compliance: al ser un adaptador Apache-2.0 sobre un modelo Mini, sirve como base de bajo coste para experimentar antes de escalar a un modelo mayor.

## Benchmarks y rendimiento

Conjunto de test congelado: 241 prompts, un pasaje de guia NIST por control, temperatura 0. Metrica: el primer identificador de control de la respuesta coincide con el esperado.

| Modelo | ID exacto | Familia correcta | Titulo coincide con el ID |
|---|---|---|---|
| v1 adapter | 142 / 241 (58,9%) | 187 (77,6%) | 174 / 241 |
| v2 adapter (este repo) | 194 / 241 (80,5%) | 212 (88,0%) | 237 / 241 |

Desglose por subconjunto:

| Subconjunto | n | v1 | v2 |
|---|---|---|---|
| El titulo del control aparece literal en el prompt | 120 | 80 | 114 |
| El titulo no aparece en el prompt | 121 | 62 | 80 |

Modelo base de referencia: en una submuestra de 40 prompts con presupuesto de 8.000 tokens acerto el ID 6 veces y no produjo respuesta final en 27 ocasiones; no se ejecuto sobre el conjunto completo. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible. Depende enteramente del modelo base Inkling-2-Mini, cuyo tamano no se especifica; el adaptador LoRA ocupa 3,0 GB en el repositorio.
- GPU recomendadas: no disponibles para el modelo base. El adaptador en si es ligero y se aplica sobre los pesos del base.
- Cabe en GPU de consumo: no determinado; condicionado por el modelo base.
- Opciones de despliegue: `transformers` + `peft` (no probado por el autor), o inferencia sobre Tinker. No hay confirmacion de soporte en vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada adaptadores comparables de mapeo a NIST SP 800-53 ni modelos de la misma categoria con los que contrastar parametros, contexto o rendimiento.

## Limitaciones y advertencias

- El texto de test es prosa de guia NIST, el mismo registro que parte de los datos de entrenamiento; la precision sobre lenguaje real de politica, hallazgos de escaneres o solicitudes de auditoria no esta medida.
- Parte de la mejora de v1 a v2 se debe a que v2 si vio el registro de guia en entrenamiento, mientras que v1 no.
- Cobertura limitada a los 300 controles base con enunciado y guia; las 872 mejoras de control no estan cubiertas.
- Un unico entrenamiento y una unica semilla; la precision en desarrollo seguia subiendo en la epoca 4, por lo que un entrenamiento mas largo no esta probado.
- Los fallos restantes suelen ser controles vecinos (IA-4 respondido como IA-2, CA-7 como PM-31, PE-2 como PE-3).
- Uso previsto para redaccion y triaje; para seleccion autoritativa de controles debe consultarse el catalogo.
- La carga local con `transformers` y `peft` no ha sido probada por el autor; las metricas provienen de Tinker.
- Riesgo de alucinacion de identificadores o titulos no cuantificado fuera del conjunto de test; sesgos conocidos no documentados.
- Restricciones de licencia: Apache-2.0, sin restricciones comerciales conocidas; los datos derivan de una obra del gobierno de EE. UU. en dominio publico.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ethanolivertroy/grc-inkling
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Etiqueta v1 del adaptador: https://huggingface.co/ethanolivertroy/grc-inkling/tree/v1-sft
- Auditoria v2: https://huggingface.co/ethanolivertroy/grc-inkling/blob/main/pipeline/v2/AUDIT.md
- Resultados v2: https://huggingface.co/ethanolivertroy/grc-inkling/blob/main/pipeline/v2/RESULTS.md
- Catalogo NIST OSCAL SP 800-53 rev5: https://github.com/usnistgov/oscal-content
