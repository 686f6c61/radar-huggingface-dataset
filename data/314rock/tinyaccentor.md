# 314rock/TinyAccentor

## Resumen

TinyAccent (v0.4.0) es un modelo neuronal de prediccion de acento lexico en ucraniano desarrollado desde cero por el autor independiente 314rock. Resuelve un problema especifico del procesamiento del ucraniano: marcar la silaba tonica de cada palabra, incluyendo homografos (heteronimos) cuyo acento depende del contexto de la frase, como en "го́ри" (montanas) frente a "гори́" (quemar). Es relevante porque ofrece una precision competitiva con modelos mucho mayores (AccentUK Light, de 483,7 MiB) ocupando solo 9,6 MiB en disco y con 52,1 MiB de RAM pico.

El sistema combina un lexico comprimido con front-coding, una CNN de caracteres en INT8 para palabras fuera de vocabulario y un encoder Transformer de 8 capas (6,45 M de parametros) con una cabeza de puntero a vocal que solo se ejecuta en frases con homografos. Se distribuye como un unico fichero INT8 `.tacc` y cuenta con motor en Rust seguro, CLI, FFI en C, wheels de Python y modulo WebAssembly, con cero dependencias en tiempo de ejecucion y una latencia de 17,8 ms p50 por frase en CPU monohilo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: lexico front-coded + CNN de caracteres INT8 + Transformer encoder de 8 capas con cabeza de puntero a vocal |
| Parametros totales | 6,45 M (solo Stage 3 Transformer); el resto son lexicos y CNN (no disponible el recuento total) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Hasta 64 tokens en Stage 3 (atencion); se recomienda dividir parrafos largos en frases |
| Tipos de cuantizacion | INT8 (unico formato empaquetado en `.tacc`) |
| Idiomas soportados | Ucraniano (uk) |
| Licencia | `apache-2.0-engine-mixed-model-provenance` (codigo del motor Apache-2.0; modelos con procedencia mixta, ver THIRD_PARTY_NOTICES.md) |
| Formato de pesos | `.tacc` (bundle INT8 de un solo fichero, compatible con runtimes v0.3.0 y v0.4.0) |

## Arquitectura y entrenamiento

El pipeline se organiza en cuatro etapas. La Stage 0 es un tokenizador y normalizador no destructivo que preserva puntuacion, mayusculas y marcas manuales de acento (por ejemplo, `за́мок` o `за+мок`). La Stage 1 (1,0 MiB) contiene lexicos comprimidos con front-coding: 76.309 entradas inequivocas o de via rapida y 44.557 homografos con mascaras de vocales candidatas en la version Extended v4. La Stage 2 (2,0 MiB) es una CNN de caracteres en INT8 para palabras fuera de vocabulario. La Stage 3 (6,6 MiB) es un encoder Transformer de 8 capas y 6,45 M de parametros en INT8, con una cabeza de puntero a vocal que solo se ejecuta en frases que contienen homografos.

El entrenamiento combina corpus naturales multidisciplinares en ucraniano con un conjunto especializado propio de 37.607 frases que cubren 1.924 formas de heteronimos ucranianos, filtrado estrictamente contra todos los benchmarks de evaluacion (cero coincidencias exactas de frase y cero 6-gramas de palabras compartidos con los conjuntos de test). No se menciona el uso de RLHF, DPO ni el numero total de tokens de entrenamiento. La innovacion destacable es la ejecucion condicional del Transformer: cuando la frase no contiene homografos se resuelve solo con el lexico, lo que explica la baja latencia.

## Capacidades

- Prediccion de acento lexico en ucraniano con salida en cuatro formatos: `acute` (`го́ри`), `plus-after` (`го+ри`), `plus-before` (`г+ори`) e `ipa` (`гˈори`).
- Desambiguacion de homografos dependiente del contexto de la frase (heteronimos).
- Preservacion de puntuacion, mayusculas y marcas manuales de acento ya presentes en la entrada.
- Manejo de palabras fuera de vocabulario mediante la CNN de caracteres.
- Ejecucion en CPU sin dependencias en tiempo de ejecucion, con bindings nativos en Rust, Python, FFI en C y WebAssembly.
- No soporta generacion de texto, razonamiento, codigo, matematicas, vision, tool calling ni agentes: es un modelo especifico de accentuacion.

## Casos de uso

- Sintesis de voz (TTS) en ucraniano: el modelo marca la silaba tonica de cada palabra antes de pasar el texto a un sistema TTS, mejorando la prosodia y la inteligibilidad de los heteronimos; su latencia de 17,8 ms por frase permite procesar texto en tiempo real.
- Locucion de audiolibros: el benchmark de audiolibros a ciegas (96,31% de precision por palabra) indica que es adecuado para narrar textos largos en los que el acento de los homografos cambia el significado.
- Aplicaciones en navegador via WebAssembly: al compilarse a WASM con un fichero de 9,6 MiB y 52 MiB de RAM pico, puede integrarse en editores web de texto ucraniano para mostrar acentos bajo demanda.
- Procesamiento por lotes en servidores sin GPU: con 13-18 ms por frase en CPU monohilo, puede accentuar corpus completos en infraestructura barata sin aceleradores.
- Herramientas de aprendizaje de ucraniano: la salida en IPA o con signo agudo permite generar transcripciones y material didactico para estudiantes.
- Normalizacion de texto para pipelines de NLP: marcar acentos de forma determinista antes de tareas de analisis morfologico o de traduccion automatica que se benefician de distinguir heteronimos.
- Sistemas embebidos o de borde: el bajo consumo de memoria y la ausencia de dependencias lo hacen viable en dispositivos con recursos limitados para lectura asistida.

## Benchmarks y rendimiento

Medidos con el binario de release en CPU monohilo; ningun conjunto de evaluacion se uso para entrenamiento, seleccion de checkpoint ni ajuste.

| Metrica | tinyAccent Extended v4 | tinyAccent Standard v3 | AccentUK Light |
|---|---:|---:|---:|
| Tamano del modelo | 9,6 MiB | 8,4 MiB | 483,7 MiB |
| RAM pico | 52,1 MiB | 47,0 MiB | 1.903 MiB |
| Latencia p50 (CPU, UNLP) | 17,8 ms | 13,3 ms | 106,5 ms |
| Precision por palabra UNLP 2025 | 96,55% (p = 0,012) | 94,83% | 96,09% |
| Precision en heteronimos UNLP 2025 | 86,07% (p = 0,021) | 81,21% | 83,81% |
| Macro-F1 en heteronimos UNLP 2025 | 72,38% | 65,59% | 69,99% |
| Heteronimos personalizados UNLP 2025 | 71,53% | 67,82% | 70,05% |
| Coincidencia exacta de frase UNLP 2025 | 72,81% | 62,38% | 70,57% |
| Precision por palabra en audiolibro a ciegas | 96,31% (p = 0,0003) | 95,66% | 95,20% |
| Precision por palabra en Mykyta dev | 97,86% (p < 10⁻⁶) | 96,61% | 96,14% |

## Requisitos de hardware

- RAM pico: 52,1 MiB en la version Extended v4 y 47,0 MiB en Standard v3.
- Almacenamiento: 9,6 MiB (Extended v4) o 8,4 MiB (Standard v3) para el fichero `.tacc`.
- GPU: no requiere GPU; funciona en CPU monohilo. No se especifican GPU recomendadas porque el modelo no las necesita.
- Cabe en cualquier GPU de consumo (y en Raspberry Pi o dispositivos similares) dado su perfil de memoria, aunque el despliegue previsto es en CPU.
- Opciones de despliegue: binario nativo Rust, CLI, wheels de Python (`tinyaccent`), FFI en C y WebAssembly. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia: 17,8 ms p50 por frase (Extended v4) y 13,3 ms (Standard v3) en CPU monohilo sobre el conjunto UNLP. No se publica throughput agregado.

## Comparativa con modelos similares

| Modelo | Tamano | RAM pico | Precision palabra UNLP 2025 | Heteronimos UNLP 2025 | Latencia p50 | Licencia |
|---|---:|---:|---:|---:|---:|---|
| tinyAccent Extended v4 | 9,6 MiB | 52,1 MiB | 96,55% | 86,07% | 17,8 ms | apache-2.0-engine-mixed-model-provenance |
| tinyAccent Standard v3 | 8,4 MiB | 47,0 MiB | 94,83% | 81,21% | 13,3 ms | apache-2.0-engine-mixed-model-provenance |
| AccentUK Light | 483,7 MiB | 1.903 MiB | 96,09% | 83,81% | 106,5 ms | no disponible |

La ventaja principal de tinyAccent Extended v4 frente a AccentUK Light es de dos ordenes de magnitud en tamano y de casi 37 veces menos RAM pico, con mayor precision en heteronimos y menor latencia. La version Standard v3 prescinde de los recursos ULIF y UberText, lo que reduce el tamano a 8,4 MiB a costa de unos 1,7 puntos de precision por palabra.

## Limitaciones y advertencias

- Stage 3 atiende sobre un maximo de 64 tokens; los parrafos largos deben dividirse en frases para no perder precision.
- Los monosilabos se dejan sin marcar por defecto.
- Los sentidos de heteronimos raros, arcaicos, dialectales o muy especializados ausentes del entrenamiento pueden fallar.
- La licencia de los modelos es `apache-2.0-engine-mixed-model-provenance`: el codigo del motor es Apache-2.0, pero los ficheros del modelo tienen procedencia mixta y requieren revisar THIRD_PARTY_NOTICES.md antes de redistribuirlos o usarlos comercialmente.
- La version Extended v4 incorpora recursos ULIF y UberText; la version Standard v3 es la alternativa con lexico abierto construida sin ellos.
- El modelo solo cubre ucraniano; no es multilingue.
- No se han publicado datos sobre sesgos ni tasas de alucinacion, aunque al ser un modelo discriminativo de acentos el riesgo de alucinacion se limita a marcas de acento incorrectas.

## Enlaces

- Hugging Face: https://huggingface.co/314rock/TinyAccentor
- Repositorio GitHub: https://github.com/314rock/TinyAccentor
- Release v0.4.0: https://github.com/314rock/TinyAccentor/releases/tag/v0.4.0
- Benchmarks detallados: https://github.com/314rock/TinyAccentor/blob/main/BENCHMARKS.md
- Avisos de terceros y procedencia: https://huggingface.co/314rock/TinyAccentor/blob/main/THIRD_PARTY_NOTICES.md
