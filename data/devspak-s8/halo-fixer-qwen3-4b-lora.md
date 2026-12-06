# devspak-s8/halo-fixer-qwen3-4b-lora

## Resumen

Halo Fixer es un adaptador LoRA sobre el modelo base Qwen/Qwen3-4B-Instruct-2507, desarrollado por el usuario devspak-s8 para la competicion White Circle Halo, en la pista `ft-hf` de post-entrenamiento. El adaptador esta especializado en una tarea muy concreta y verificable: dado un artefacto Python defectuoso junto con la salida exacta de una suite de `unittest` sellada que falla sobre el, devolver el fichero o ficheros corregidos completos de forma que esa misma suite pase.

El adaptador cubre dos familias de tareas. La primera, `token_auth`, consiste en reparar un verificador de JWT HS256 con un unico fallo de seguridad plantado (aceptar `alg=none`, omitir la verificacion de firma, omitir la comprobacion de expiracion u omitir la comprobacion de `iat` futuro). La segunda, `pqc_migration`, migra criptografia heredada (RSA-PSS, ECDSA-P256, Ed25519, RS256, ES256, EdDSA, RSA-OAEP y X25519) a algoritmos post-cuanticos ML-DSA-65 (FIPS 204) y ML-KEM-768 (FIPS 203), usando las APIs reales de `cryptography` 50.0.1.

El modelo es relevante por su enfoque de evaluacion estrictamente guiado por verificador y por el salto medido frente al modelo base: 20/20 casos superados frente a 9/20 del base en un conjunto retenido de 20 casos. Se publica bajo licencia Apache 2.0 y el repositorio ocupa 0,3 GB, correspondiente solo a los pesos del adaptador, no al modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) con adaptador LoRA sobre proyecciones de atencion y MLP |
| Parametros totales | 4,15 mil millones (modelo base); adaptador con 132.120.576 parametros entrenables (3,18 %) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen3-4B-Instruct-2507) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 64 y alpha 128 aplicado sobre todas las proyecciones de atencion y MLP del modelo base Qwen3-4B-Instruct-2507. El entrenamiento se realizo sobre 1.000 filas generadas con semillas 2000-2999, disjuntas del conjunto de evaluacion, empaquetadas en 311 ejemplos y ejecutadas durante 60 pasos de optimizador en 3 epocas. El entrenamiento completo tardo 459,3 segundos en una H100 de Modal, con semilla 42 y una perdida media final de entrenamiento de 0,03417. El generador de datos es `zyntry/data/generate.py` en el fork publico, y el conjunto de datos esta disponible publicamente.

La innovacion tecnica principal no esta en la arquitectura sino en el paradigma de entrenamiento y evaluacion: el modelo aprende a mapear un fallo funcional concreto (salida de tests) a una correccion completa del fichero, sin acceso al codigo de test. El prompt esperado incluye el fichero roto, la salida de fallo sellada y la instruccion de devolver los ficheros corregidos como bloques `### FILE: <path>` seguidos de un bloque de codigo cercado. No se documenta en la informacion disponible el uso de RLHF o DPO; el entrenamiento parece ser un ajuste supervisado sobre pares generados.

## Capacidades

- Reparacion de codigo Python guiada por verificador: dado un fichero roto y la salida de una suite `unittest` que falla, devuelve el fichero corregido completo.
- Reparacion de fallos de seguridad en verificadores JWT HS256: `accept_none_alg`, `skip_signature`, `skip_expiry` y `skip_future_iat`.
- Migracion criptografica post-cuantica: transforma RSA-PSS, ECDSA-P256, Ed25519, RS256, ES256, EdDSA, RSA-OAEP y X25519 a ML-DSA-65 (FIPS 204) y ML-KEM-768 (FIPS 203).
- Uso de APIs reales de `cryptography` 50.0.1 en la imagen Halo.
- Salida estructurada en bloques `### FILE: <path>` con bloques de codigo cercados, apta para parseo automatico.
- Capacidades generales de generacion de texto, razonamiento y codigo heredadas del modelo base Qwen3-4B-Instruct-2507.
- Soporte de tool calling y agentes: no documentado en la informacion disponible para el adaptador (el modelo base Qwen3 podria tenerlo, pero no se confirma aqui).
- Capacidades multilingues: limitadas al ingles segun la model card.

## Casos de uso

- Reparacion automatica de verificadores JWT en pipelines de seguridad: el adaptador recibe el fichero del verificador y la salida de la suite de tests que falla, y devuelve el fichero corregido con el fallo de seguridad subsanado, lo que permite integrarlo en un paso de CI que proponga un parche antes de la revision humana.
- Migracion asistida a criptografia post-cuantica: en un proceso de modernizacion de una base de codigo que usa RSA, ECDSA o X25519, el modelo transforma los modulos afectados a ML-DSA-65 o ML-KEM-768 usando las APIs de `cryptography` 50.0.1, reduciendo el trabajo manual de traduccion de primitivas.
- Generacion de parches en un flujo de "test-first repair": cuando una suite de tests sellada falla en un artefacto Python, el modelo produce el fichero completo corregido que hace pasar la suite, util para entornos donde el codigo de test no es accesible al desarrollador.
- Formacion y evaluacion de pipelines de reparacion de codigo: al estar publicado el dataset y el script de evaluacion, sirve como referencia reproducible para medir tecnicas de post-entrenamiento guiado por verificador en tareas de seguridad y migracion criptografica.
- Auditoria de codigo criptografico heredado: el adaptador puede señalar y corregir patrones de verificacion JWT inseguros en revisiones de codigo, devolviendo la version corregida para comparacion con la original.
- Prototipado de asistentes de migracion en entornos controlados: en un sandbox con la imagen Halo y la suite de tests, el modelo permite iterar rapidamente sobre candidatos de migracion antes de validarlos con la suite real.

## Benchmarks y rendimiento

Resultados medidos en la imagen publica Halo 1.3.0 sobre una H100 de Modal, en 20 casos retenidos (semillas 9000-9019), decodificacion greedy, maximo 1536 tokens nuevos, tres repeticiones.

| Modelo | Superados | Tasa de exito | Wilson 95 % |
|---|---|---|---|
| Qwen3-4B-Instruct-2507 (base) | 9/20 | 0,45 | 0,258 a 0,658 |
| Este adaptador (checkpoint-60) | 20/20 | 1,00 | 0,839 a 1,000 |

Desglose por familia:

| Familia | Base | Adaptador |
|---|---|---|
| `token_auth` | 7/10 | 10/10 |
| `pqc_migration` | 2/10 | 10/10 |

Un segundo conjunto de 20 casos con semillas 10000-10019 tambien supero 20/20 en las tres repeticiones. La referencia mock pasa 20/20 en ese conjunto y el artefacto roto mock pasa 0/20, lo que confirma que el arnes puede tanto aprobar como suspender.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al tratarse de un adaptador LoRA sobre un modelo de 4,15 mil millones de parametros, los requisitos son los del modelo base. En fp16 se estiman en torno a 8-9 GB solo para pesos, mas overhead de activaciones y cache KV.
- GPU recomendadas: el entrenamiento se realizo en una H100 de Modal. Para inferencia, una A100 o H100 ofrecen margen amplio; una RTX 4090 (24 GB) deberia ser suficiente en fp16 o cuantizacion de 8 bits.
- Cabe en GPU de consumo: previsiblemente si en RTX 4090, RTX 3090 y GPUs con 24 GB o mas; en GPUs de 16 GB requeriria cuantizacion del modelo base.
- Opciones de despliegue: PEFT + Transformers (documentado en la model card), vLLM, TGI y llama.cpp/Ollama previa fusion del adaptador con el modelo base y conversion a GGUF; no se documentan recetas especificas para estas ultimas.
- Latencia y throughput estimados: no disponibles. El unico dato de rendimiento es el tiempo de entrenamiento (459,3 segundos en una H100 para 60 pasos).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Halo Fixer (este adaptador) | 4,15 B (base) + 132 M (LoRA) | no disponible | Reparacion de codigo guiada por verificador y migracion post-cuantica | apache-2.0 | Hugging Face |
| Qwen3-4B-Instruct-2507 (base) | 4,15 B | no disponible | Modelo generalista de instrucciones | apache-2.0 | Hugging Face |
| Alternativas especializadas en reparacion de codigo | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre otros adaptadores o modelos directamente comparables en la misma tarea de reparacion guiada por verificador con migracion post-cuantica.

## Limitaciones y advertencias

- Los 20 casos retenidos usan las mismas familias de plantillas que el entrenamiento; un 20/20 no es prueba de migracion de codigo general.
- Los tests sellados comprueban comportamiento funcional, pero no canales laterales, gestion de claves, diseno de protocolo, cadenas de certificados ni cadena de suministro.
- El adaptador se entreno con 1.000 filas generadas y puede no generalizar a codigo Python real arbitrario.
- No debe usarse la salida sin revision humana y sin una suite de tests propia.
- El modelo esta orientado al ingles; no se documenta soporte multilingue.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3-4B-Instruct-2507 tiene su propia licencia que debe respetarse.
- Riesgo de alucinacion: al generar ficheros completos, puede introducir cambios no solicitados o incorrectos que pasen los tests pero degraden el codigo; la validacion con tests propios es imprescindible.
- No se documentan sesgos conocidos en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/devspak-s8/halo-fixer-qwen3-4b-lora
- Dataset de entrenamiento: https://huggingface.co/datasets/devspak-s8/halo-fixer-dataset
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Competicion White Circle Halo: https://whitecircle.com/halo/competition
