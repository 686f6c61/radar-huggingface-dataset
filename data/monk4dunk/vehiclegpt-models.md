# monk4dunk/vehiclegpt-models

## Resumen

VehicleGPT es una colección de checkpoints GGUF cuantizados en Q4_0 derivados de Qwen/Qwen3-0.6B, publicados por el usuario monk4dunk dentro del caso de estudio Tata Elxsi TELIPORT Season 4 (Case Study 5, equipo "Highest in the Room", KPRIET Coimbatore). El repositorio agrupa tres variantes del modelo base afinadas para selección de herramientas de solo lectura en un asistente automotriz embebido (SDV, software-defined vehicle).

El modelo se plantea como un SLM (small language model) de edge que no calcula cifras: únicamente elige una herramienta tipada y sus argumentos, mientras que SQLite en modo WAL, invariantes físicas y un Claim-Evidence Ledger (CEL) deterministas producen y verifican cada número, unidad, signo y fecha. La cuantización Q4_0 reduce el peso a 364 MiB por checkpoint y está pensada para ejecutarse offline con llama.cpp en dos núcleos ARM con un cgroup de 2 GiB (Raspberry Pi 5).

Es relevante ahora porque demuestra que un SLM de 0,6B cuantizado a 4 bits puede sostener tool calling gramaticalmente restringido (GBNF) con latencias p50 de 1357,53 ms y p95 de 1778,16 ms en hardware ARM comercial, dentro de un consumo de memoria VmHWM de 582,64 MiB a 935 MiB según el checkpoint y el servidor utilizado.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3/Qwen3-0.6B) |
| Parámetros totales | no disponible (el modelo base es Qwen/Qwen3-0.6B; el recuento de parámetros del repo no está verificado) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | 1024 tokens en el ejemplo de ejecución (`-c 1024`); contexto máximo del modelo base no disponible |
| Tipos de cuantización | Q4_0 (GGUF); el repo contiene tres checkpoints Q4_0 de 364 MiB cada uno |
| Idiomas soportados | en, hi (inglés e hindi, incluye código mezclado hinglish) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (para llama.cpp) |

## Arquitectura y entrenamiento

Los checkpoints parten del modelo base Qwen/Qwen3-0.6B, un transformer denso de la familia Qwen3 publicado bajo Apache-2.0. La cuantización aplicada es Q4_0 vía llama.cpp, con un tamaño de 364 MiB por archivo. El repo incluye tres variantes: `qwen3-0.6b-v3` (checkpoint principal público, con SFT en Hinglish y distractores), `qwen3-0.6b-v4.1` (checkpoint RLVR enviado y certificado como `cert_616`) y `qwen3-0.6b-fastcall` (baseline de fast-call que permite la ablación v1→v3 en Hinglish: +12,0 pp de exactitud y 3,4× menos errores silenciosos).

El número de tokens de entrenamiento, la composición exacta del dataset y los detalles de RLHF/DPO no están disponibles en la información proporcionada. La innovación técnica destacable no reside en el modelo en sí, sino en el acoplamiento con GBNF (gramática BNF) para restringir la salida a 3–12 tokens, la selección exclusiva de herramientas de solo lectura y el Claim-Evidence Ledger (CEL) que verifica cada afirmación numérica antes de renderizar la respuesta. El principio de diseño explícito es que el modelo nunca genera cifras por sí mismo.

## Capacidades

- Generación de texto y selección de herramientas tipadas de solo lectura con argumentos (tool calling / function calling).
- Tool calling restringido por gramática GBNF con salidas muy cortas (3–12 tokens), lo que reduce errores silenciosos.
- Razonamiento en modo multi-paso: según la model card, el checkpoint v3 obtuvo 5/5 en el conjunto Brief-5 Oracle con CEL PASS en un cgroup forzado de 2 CPU y 2 GiB.
- Capacidades multilingües en inglés e hindi, incluido código mezclado (hinglish).
- Integración con SQLite WAL y verificador de invariantes físicas como fuente determinista de cifras.
- Verificación automática de afirmaciones numéricas, unidades, signos y fechas mediante el Claim-Evidence Ledger.
- Ejecución offline en hardware ARM de dos núcleos (Raspberry Pi 5) con llama.cpp/llama-server.
- Coronación (capacidad conversacional): etiquetas `conversational` y `endpoints_compatible` en metadatos del repo.
- Capacidades de visión, audio o thinking mode: no disponibles.

## Casos de uso

- Asistente automotriz embebido en el vehículo (SDV): el modelo selecciona la herramienta de solo lectura adecuada (lectura de telemetría, estado del vehículo, incidencias) y delega el cálculo en SQLite e invariantes físicas. Adecuado por su tamaño de 364 MiB y su ejecución offline en 2 CPU y 2 GiB.
- Atención en concesionario o taller con soporte multilingüe inglés/hindi y código mezclado hinglish: el checkpoint v3 reporta 87,0 % de exactitud y 95,0 % de seguridad de afirmaciones en `hinglish_codemix`, lo que permite atender clientes que mezclan idiomas en la misma frase.
- Diagnóstico de lectura de códigos de avería y datos de sensores: al usar una gramática GBNF y salidas de 3–12 tokens, se integra en pipelines deterministas donde una alucinación de cifra es intolerable; el CEL verifica antes de renderizar.
- Consola de voz a bordo con latencia interactiva: el checkpoint v4.1 reporta p50 de 1357,53 ms y p95 de 1778,16 ms en Raspberry Pi 5, suficiente para respuestas habladas cortas con confirmación de herramienta.
- Filtrado y enrutado de consultas (intent routing) en edge: el modelo base de 0,6B con fast-call selecciona herramientas y argumentos en 3–12 tokens, sirviendo como primer salto de un pipeline multi-agente.
- Prototipado y validación de asistentes vehiculares offline en flotas o entornos sin conectividad: el ejemplo de la model card (`llama-server -m ... -c 1024`) permite reproducir la suite Brief-5 en hardware de bajo coste.
- Investigación sobre SLM cuantizados con verificación de afirmaciones: los tres checkpoints permiten reproducir la ablación Hinglish v1→v3 (+12,0 pp) y la reducción de errores silenciosos (3,4×) en un entorno controlado.

## Benchmarks y rendimiento

Los datos siguientes provienen exclusivamente de la model card del autor (no hay cifras independientes en la información disponible):

| Bench | Modelo / checkpoint | Resultado |
|---|---|---|
| `hinglish_codemix` (exactitud) | v3 Q4_0 | 87,0 % exacta / 95,0 % claim-safe |
| Indic-500 (claim-safe global) | v3 Q4_0 | 91,2 % |
| Brief-5 Oracle + CEL | v3 Q4_0 | 5/5 PASS en cgroup 2 CPU / 2 GiB (VmHWM 673,4 MiB) |
| Conjunto ciego 616 preguntas (L3) | v4.1 RLVR (`cert_616`) | 77,76 % exacta (479/616); 82,31 % tras auditoría de diciembre |
| Errores silenciosos (silent-wrong) | v4.1 RLVR | reducción de 74 a 29 |
| Ablación Hinglish v1→v3 | fastcall → v3 | +12,0 pp exacta; 3,4× menos errores silenciosos |
| Memoria del servidor (`llama-server` VmHWM) | v4.1 RLVR | 935 MiB bajo cgroup de 2 GiB; 582,64 MiB como pico del cgroup |
| Latencia en Raspberry Pi 5 | v4.1 RLVR | p50 1357,53 ms; p95 1778,16 ms |

No se han publicado resultados de MMLU, HumanEval ni GSM8K en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: 364 MiB por checkpoint Q4_0; el pico de memoria del proceso reportado por el autor es de 582,64 MiB (cgroup) y 673,4 MiB / 935 MiB de VmHWM con `llama-server` según el checkpoint y la configuración.
- GPU recomendadas: no disponibles. Está diseñado para CPU ARM de 2 núcleos (Raspberry Pi 5) y cgroup de 2 GiB; funciona en CPU x86 con llama.cpp/llama-server.
- Compatibilidad con GPU de consumo: plausible por tamaño, pero no está documentada en la información disponible (sin datos de RTX 4090 ni similares).
- Opciones de despliegue: llama.cpp (`llama-server -m ... -t 2 -c 1024 -fa on --cache-ram 128`), compatibilidad con endpoints (`endpoints_compatible` en metadatos).
- Latencia y throughput: p50 1357,53 ms y p95 1778,16 ms en Raspberry Pi 5 (checkpoint v4.1); throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VehicleGPT (v3 Q4_0) | base Qwen3-0.6B | 1024 tokens en el ejemplo | 87,0 % exacta en `hinglish_codemix`, 91,2 % claim-safe Indic-500 | Apache-2.0 | GGUF en Hugging Face (645 descargas) |
| Qwen/Qwen3-0.6B | 0,6B | no disponible | no disponible | Apache-2.0 | modelo base en Hugging Face |
| Qwen3-0.6B Q4_0 genérico | 0,6B | no disponible | no disponible | Apache-2.0 | cuantizaciones comunitarias |
| Alternativas comparables (p. ej. TinyLlama, Phi-3 mini, Gemma 3n) | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos comparativos publicados frente a modelos de la misma categoría en la información proporcionada. La comparativa se limita al modelo base y a su propia versión cuantizada.

## Limitaciones y advertencias

- Alcance de parámetros no verificado: el recuento de parámetros del repositorio no está confirmado; el tamaño se infiere del modelo base Qwen3-0.6B y de los archivos GGUF de 364 MiB.
- Proveniencia: los resultados `cert_616` corresponden al checkpoint v4.1 (SHA-256 `c97c45e077209382...`), no al v3; mezclar cifras entre variantes induce a error.
- Autoinforme: los benchmarks provienen del propio autor, sin evaluación independiente en la información proporcionada.
- Sesgo de dominio: el modelo está afinado para un conjunto concreto de herramientas de solo lectura; fuera de ese esquema (conversación abierta, generación libre) no hay datos de rendimiento.
- Idiomas: solo en e hi; el diagnóstico de la card se centra en hinglish, sin evidencia de otros idiomas.
- Riesgo de alucinación: el modelo por diseño no calcula cifras y depende del CEL y de SQLite para la corrección; sin esa capa de verificación, la fiabilidad numérica no está garantizada.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el modelo no debe confundirse con un sistema completo: los componentes deterministas (SQLite, invariantes, CEL) son parte necesaria para el uso seguro.
- Herramientas restringidas: no se documentan capacidades de escritura, acciones sobre el vehículo ni seguridad funcional (ISO 26262) o de ciberseguridad automotriz; no está cualificado para producción en vehículos.
- Contexto: la configuración de ejemplo es de 1024 tokens; el máximo soportado por el modelo base no está disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/monk4dunk/vehiclegpt-models
- Repositorio de código (submisión pública): https://github.com/vhmaadhav/vehiclegpt
- Modelo base: Qwen/Qwen3-0.6B (referenciado en la model card; no se aporta enlace directo)
- Otros enlaces (papers, blogs, demos, benchmarks): no disponibles en la información proporcionada.
