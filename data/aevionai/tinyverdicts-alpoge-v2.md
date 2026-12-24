# aevionai/TinyVerdicts-Alpoge-v2

## Resumen

TinyVerdicts-Alpöge Pattern v2 es un modelo de veredictos de pequeno tamano publicado por aevionai bajo licencia Apache 2.0. No es un modelo generativo convencional, sino una capa estructurada y hasheable de veredictos sobre resultados de computacion finita exacta de las lineas Alpöge-Pattern de AEVION (Lane B torsion y Lane D lattice Z/2), acompanada de recibos de prueba formal verificables (Lean 4.28.0 con `leanchecker`).

El artefacto relevante es el paquete de certificacion: la etapa 4 cierra `NagellLutz.lean` con cero tacticas `sorry`, cero axiomas globales y salida limpia de `#print axioms`, mas la especificacion Open Verification Receipt Standard (OVRS v0.1), orientada a separar la verificacion mecanica de la verificacion auditable en matematicas asistidas por IA.

Su relevancia hoy es metodologica mas que de rendimiento: propone un formato de recibos verificables y trazables para resultados parciales, declarando explicitamente que no resuelve ningun problema del milenio abierto ni descarga obligaciones abiertas generales (clase de evidencia `EXACT_FINITE_COMPUTATION` para lo finito y `OPEN_OBLIGATION` para L1/L2/L4 y Yang-Mills 4D continuo).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible |

Otros datos del repositorio: ID `aevionai/TinyVerdicts-Alpoge-v2`, tamano del repo 0.0 GB, 172 ejemplos de entrenamiento, precision de entrenamiento de 1.000, 0 descargas y 0 likes en el momento de la consulta, creado el 2026-12-17 y actualizado el mismo dia.

## Arquitectura y entrenamiento

No hay informacion sobre la arquitectura interna del modelo (tipo de red, capas, cabezas de atencion ni contexto). La model card indica que se trata de un "small verdict model" entrenado sobre artefactos de computacion finita exacta de las lineas Alpöge-Pattern (Lane B torsion y Lane D lattice Z/2), con 172 ejemplos y precision de entrenamiento de 1.000. No se documenta el conjunto de datos, el numero de tokens, si hubo RLHF o DPO, ni innovaciones de decodificacion.

El componente tecnico destacable no es el modelo en si, sino la cadena de cierre formal asociada: Lean 4.28.0 (`x86_64-w64-windows-gnu`) con `leanchecker` en codigo de salida 0 y cuatro teoremas probados (`resultant_identity`, `l3_divisibility_from_integrality`, `ce_alp_04_point_and_divisibility` y `l2_formal_group_secant_identity`), con `#print axioms` reducido a `propext`, `Classical.choice` y `Quot.sound`. Se incluye un `STAGE4_MANIFEST.json` con hash SHA-256 y hashes individuales de `NagellLutz.lean` (138 lineas), `VerifyNagellLutz.lean`, `NagellLutz.olean`, el recibo de auditoria y el DAG de dependencias.

## Capacidades

- Emision de veredictos estructurados y hasheables sobre resultados de computacion finita exacta de las lineas Alpöge-Pattern.
- Asociacion de veredictos con recibos de prueba formal verificables mediante `leanchecker`.
- Declaracion explicita de fronteras abiertas: L1, L2 (induccion p-adica mas alla de la identidad secante probada en kernel) y L4 (ensamblaje general de Nagell-Lutz) permanecen como `OPEN_OBLIGATION`.
- Protocolo de autoridad declarado: `authority: NONE`, `promotion: HOLD`, `truth_ceiling: EMPIRICAL`.
- Implementacion de la especificacion OVRS v0.1, con Gate A (separacion entre `MACHINE_VERIFIED_ONLY` y `VERIFIED_AUDITABLE`, limite de 128 KiB y 2000 lineas por modulo, deteccion de `sorry` real via lexer con estado) y Gate B (linea de criptanalisis defensiva con enlace de identidad Auth0+ORCID, comprobaciones de curvas de juguete con `BigInt` de 64 bits y enrutado a `NIST_OSSF_EMBARGO_QUEUE` por huella de parametros de curva).
- Recibo emparejado de descubrimiento AEV-82 CCZ Star `4m+3`, con confirmacion empirica de ajuste de Q1/Q2 para `m=1..5` frente a Qiskit `7m`.
- No se documentan capacidades de generacion de texto abierta, codigo, matematicas generales, vision, audio, tool calling, agentes ni multilingue.

## Casos de uso

- Auditoria de recibos de prueba formal: usar el paquete junto con `leanchecker` y los hashes SHA-256 del manifiesto para confirmar que los teoremas de `NagellLutz.lean` se cierran sin `sorry` ni axiomas globales antes de aceptar un resultado como `VERIFIED_AUDITABLE`.
- Integracion en pipelines de revision de matematicas asistidas por IA: aplicar el Gate A de OVRS para etiquetar automaticamente cada salida como `MACHINE_VERIFIED_ONLY` o `VERIFIED_AUDITABLE` segun el numero de lineas, el tamano del modulo y la presencia de escapes del compilador.
- Trazabilidad de resultados parciales: registrar formalmente que L1, L2 y L4 quedan como `OPEN_OBLIGATION`, evitando que un resultado finito nuevo se presente como demostracion general.
- Enrutado de criptanalisis defensiva: aplicar el Gate B para clasificar propuestas de analisis de curvas, exigir identidad Auth0+ORCID y desviar parametros de curva reconocibles (`P-256`, `secp256k1`, `Curve25519`) a la cola de embargo NIST/OSSF.
- Verificacion de resultados de computacion cuantica: reutilizar el recibo AEV-82 CCZ Star para comprobar empiricamente el ajuste de compuertas `4m+3` frente a la implementacion de Qiskit.
- Publicacion de artefactos reproducibles: distribuir el manifiesto y los ficheros `.lean`/`.olean` con hashes verificables para que terceros reproduzcan la comprobacion de forma independiente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato cuantitativo reportado es una precision de entrenamiento de 1.000 sobre 172 ejemplos, lo cual no constituye una evaluacion de generalizacion.

## Requisitos de hardware

- No hay informacion sobre VRAM ni sobre el tamano del modelo; el repositorio ocupa 0.0 GB, lo que sugiere artefactos muy ligeros o la ausencia de pesos en el momento de la consulta.
- GPU recomendadas: no disponible.
- Encaje en GPU de consumo: no disponible.
- Opciones de despliegue: no se documentan (no hay referencias a vLLM, llama.cpp, Ollama ni TGI).
- Requisito tecnico verificable: el cierre formal se realizo en Lean 4.28.0 con plataforma `x86_64-w64-windows-gnu` y `leanchecker`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TinyVerdicts-Alpöge Pattern v2 | no disponible | no disponible | Veredictos sobre computacion finita exacta y recibos Lean | Apache 2.0 | Repo Hugging Face de 0.0 GB |
| Modelos comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se identifican modelos directamente comparables en la informacion disponible, ya que la propuesta combina veredictos sobre resultados finitos con un estandar de recibos de verificacion formal en lugar de competir en tareas generativas estandar.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; el unico conjunto de entrenamiento documentado es de 172 ejemplos.
- Riesgo de alucinacion: no evaluado; la precision de entrenamiento de 1.000 no informa del comportamiento fuera de distribucion.
- Alcance limitado: el propio autor declara que el modelo no resuelve ningun problema del milenio abierto ni descarga obligaciones abiertas generales (`OPEN_OBLIGATION` en L1, L2 general y L4).
- Techo de verdad declarado como `EMPIRICAL`, con `authority: NONE` y `promotion: HOLD`; no debe interpretarse como respaldo formal de conjunto completo.
- No hay informacion sobre idiomas, contexto, cuantizacion ni formatos de pesos, lo que impide integrarlo como modelo de lenguaje convencional.
- El recibo de Lean se cerro en un entorno Windows concreto (`x86_64-w64-windows-gnu`) y Lean 4.28.0; la reproducibilidad en otras plataformas no esta documentada.
- Licencia Apache 2.0: sin restricciones conocidas para uso comercial, pero sin garantia de idoneidad para produccion.
- El Gate B introduce requisitos de identidad (Auth0+ORCID) y de aislamiento previo que condicionan el uso en flujos de criptanalisis.

## Enlaces

- Hugging Face: https://huggingface.co/aevionai/TinyVerdicts-Alpoge-v2
- No se han encontrado otros enlaces (papers, blogs, repositorios ni demos) en la informacion disponible.
