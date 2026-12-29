# AdamAlgaert/Muse-Glimmer-1.5-30B-GGUF-loom

## Resumen
AdamAlgaert/Muse-Glimmer-1.5-30B-GGUF-loom es un paquete de despliegue para Loom (programas `.loom` y una tarjeta `model.json`) que empaqueta el checkpoint GGUF sin modificar `meta-models/Muse-Glimmer-1.5-30B-GGUF`, en concreto la variante `Muse-Glimmer-1.5-30B-INT4-Q4_K.gguf`. Lo genera el autor AdamAlgaert con el flujo de trabajo `loom-skills` sobre una GPU AMD Radeon AI PRO R9700 y se publica como un repositorio independiente en Hugging Face.

El modelo base es multimodal (pipeline `image-text-to-text`) con 30.000 millones de parametros nominales, cuantizacion Q4_K y una longitud de contexto nativa declarada de 1.048.576 tokens. Su relevancia reside en la integracion para aceleradores AMD Radeon via el runtime `hrx-loom` (`loom-serve`), que ademas incorpora decodificacion especulativa con borrador DFlash y presets (`full`, `draft`, `text`, `vision`) que ajustan el contexto servido y la estrategia de drafting segun la carga.

El repositorio tiene 373 descargas, 0 likes y un tamano de 0,0 GB, lo que indica que la carga de artefactos pesados puede estar incompleta o gestionada fuera del repo (por ejemplo, mediante `loom-fetch` contra el modelo base). La licencia declarada es MIT.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base multimodal image-text-to-text; el paquete lo compila a kernels Loom para R9700) |
| Parametros totales | 30B (segun nombre del checkpoint) |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens nativos (contexto servido por preset: `text` y `vision` hasta 262.144; `draft` hasta 196.608; `full` hasta 174.080, con `--pool_backing=elastic` y presupuesto de memoria de 34.000.000.000 bytes) |
| Tipos de cuantizacion | Q4_K (INT4-Q4_K), unica variante incluida como base |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (checkpoint base) + artefactos `.loom` y `model.json` propios del runtime Loom |

## Arquitectura y entrenamiento
No se dispone en la informacion proporcionada de detalles de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF/DPO o etapas de ajuste). Lo que si documenta el paquete es el pipeline de compilacion y ejecucion para AMD: kernels generados para R9700 con GEMM de decodificacion WMMA de tamano medio para epocas de 9 a 32 filas, atencion de decodificacion con split-K por rejilla exacta para capas completas y deslizantes (`sliding layers`), drafting en arbol DFlash con profundidad adaptativa, lanzamientos fusionados de prefill y proyeccion, y reglas de solapamiento y proyecciones pequenas.

La revision v5 recompila el paquete con el ejemplo Muse-Glimmer de `loom-skills` main `115655e4`, editado para el manejo de vision e imagenes ATEM15 del modelo. El preset `full` usa profundidad DFlash 7 para que las peticiones con imagen sean identicas bit a bit entre ejecucion con y sin drafting; los programas se compilan para profundidades 1 a 15, y el preset solo texto `draft` usa profundidad 15 con profundidad superficial adaptativa 7. Los presets `text` y `vision` desactivan el drafting. Los parametros de muestreo recomendados por Meta se aplican via `generator.dirty_choices` (temperature 1.0, top_p 0.95, top_k 64).

## Capacidades
- Generacion de texto e inferencia multimodal de tipo image-text-to-text (etiquetas `vision` y `image-text-to-text`).
- Razonamiento configurable mediante `reasoning_effort` (el ejemplo de la model card usa `low`), lo que sugiere un modo de esfuerzo de razonamiento ajustable; no se detalla el formato interno ni las etiquetas think.
- Compatibilidad con la API de chat de OpenAI (`/v1/chat/completions`) a traves de `loom-serve` en `127.0.0.1:8080`.
- Decodificacion especulativa con DFlash (borrador en arbol) y profundidad adaptativa para acelerar la decodificacion en el hardware objetivo.
- Contexto efectivo ampliado: hasta 1.048.576 tokens nativos, con hasta 262.144 tokens servidos por peticion en los presets `text` y `vision`.
- Concurrencia: la model card reporta mediciones agregadas con 4 streams simultaneos.
- Soporte de tool calling / function calling y agentes: no disponible en la informacion proporcionada.

## Casos de uso
- Analisis de documentos masivos en AMD: el preset `text` sirve hasta 262.144 tokens por peticion, lo que permite resumir o consultar contratos, informes o bases de codigo extensas en una sola pasada sobre una R9700 sin segmentar el contexto.
- Procesamiento de imagenes con calidad determinista: el preset `full` mantiene salidas identicas bit a bit entre ejecucion con y sin drafting, adecuado para pipelines de vision donde la reproducibilidad es requisito (auditoria de capturas, extraccion estructurada de imagenes).
- Inferencia de baja latencia en estaciones de trabajo Radeon: las mediciones locales a 210 W reportan 107,47 tokens/s en prompt corto y 110,67 tokens/s a 2K de contexto, utiles para asistentes interactivos en hardware AMD de sobremesa sin depender de CUDA.
- Servicio multiusuario moderado: con 4 streams el paquete v5 alcanza 244,10 tokens/s agregados, cifra que permite atender un pequeno equipo de desarrollo con un unico acelerador.
- Ingesta de contextos muy largos con coste de prefill controlado: el prefill se mantiene entre 1.456 y 1.589 tokens/s segun el documento (1K a 32K), lo que hace viable procesar lotes de PDFs o transcripciones de decenas de miles de tokens por hora.
- Despliegue gestionado con Lemonade: `lemonade pull AdamAlgaert/Muse-Glimmer-1.5-30B-GGUF-loom` ofrece un punto de entrada unico para entornos donde no se quiere invocar `loom-fetch`/`loom-serve` manualmente.
- Prototipado de decodificacion especulativa: el preset `draft` (profundidad DFlash 15 con profundidad adaptativa 7) sirve de base para experimentar con borradores y medir ganancias de decodificacion en texto.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card incluye unicamente mediciones locales de desarrollo en AMD Radeon AI PRO R9700, todas con limite de potencia de 210 W (`power1_cap=210000000` uW) y preset `full`, comparando el paquete antiguo con el v5:

| Metrica | Paquete antiguo (tok/s) | Paquete v5 (tok/s) | v5 / antiguo |
|---|---:|---:|---:|
| Decodificacion, prompt corto | 78,93 | 107,47 | 1,362x |
| Decodificacion, contexto 2K | 79,06 | 110,67 | 1,400x |
| Decodificacion, contexto 32K | 67,18 | 106,61 | 1,587x |
| Prefill, documento 1K | 1456,35 | 1494,25 | 1,026x |
| Prefill, documento 2K | 1505,85 | 1551,60 | 1,030x |
| Prefill, documento 8K | 1535,20 | 1588,90 | 1,035x |
| Prefill, documento 16K | 1517,80 | 1575,25 | 1,038x |
| Prefill, documento 32K | 1453,80 | 1515,80 | 1,043x |
| 4 streams, decodificacion agregada | 165,50 | 244,10 | 1,475x |

Advertencia explicita del autor: son mediciones locales de desarrollo, no resultados de DevLab ni valores estandar de rendimiento del modelo; `info.json` no contiene una sesion de rendimiento estandar. `llama.cpp` no se volvio a ejecutar a ese limite de potencia, por lo que no hay comparativa directa en las mismas condiciones.

## Requisitos de hardware
- VRAM/presupuesto de memoria: el ejemplo de la model card fija `--memory_bytes=34000000000` (34 GB) con `--pool_backing=elastic` para servir hasta 174.080 tokens por peticion en la R9700. El pool crece bajo demanda dentro de ese presupuesto.
- GPU objetivo: AMD Radeon AI PRO R9700 (arquitectura Radeon R9700, kernels y drafting compilados especificamente para ella). Todas las mediciones publicadas se hicieron en esa tarjeta a 210 W.
- Compatibilidad con GPU de consumo: no disponible; no hay evidencia de ejecucion en RTX 4090, RX consumer ni en GPUs inferiores, y el paquete esta generado para el backend `amdgpu://`.
- Opciones de despliegue: `loom-serve` via `hrx-loom[hf]==0.3.0` con `loom-fetch` para descargar el paquete, o Lemonade como capa de gestion (`lemonade pull`). No se menciona soporte con vLLM, TGI, llama.cpp ni Ollama para este paquete.
- Latencia y throughput: decodificacion de 107,47 a 110,67 tokens/s en prompts cortos y contexto 2K, 106,61 tokens/s a 32K; prefill entre 1.456 y 1.589 tokens/s de 1K a 32K; 244,10 tokens/s agregados con 4 streams. Valores medidos a 210 W en R9700 con `completion_spin_ns=4294967295` (espera activa).
- Ajuste adicional: `completion_spin_ns=4294967295` activa la espera activa de finalizacion en GPU, lo que consume CPU mientras hay trabajo en vuelo pero mejora las cifras anteriores.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AdamAlgaert/Muse-Glimmer-1.5-30B-GGUF-loom (v5) | 30B | 1.048.576 nativos; 174.080 servidos en `full`, 262.144 en `text`/`vision` | `.loom` + `model.json` sobre GGUF Q4_K; `loom-serve` (AMD R9700) | MIT | Hugging Face, 373 descargas, 0 likes |
| Paquete antiguo del mismo modelo | 30B | Igual (174.080 en `full`) | `.loom` con kit parcheado a mano; `loom-serve` | MIT | Sustituido por la revision v5 |
| meta-models/Muse-Glimmer-1.5-30B-GGUF | 30B | No disponible en la informacion | GGUF (INT4-Q4_K) | No disponible en la informacion | Hugging Face (checkpoint base) |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

No se proporcionan datos de modelos competidores de terceros ni de `llama.cpp` a 210 W, por lo que la unica comparacion cuantificada disponible es la del paquete v5 frente al paquete antiguo del propio autor (hasta 1,587x en decodificacion a 32K de contexto y 1,475x en agregado de 4 streams).

## Limitaciones y advertencias
- Alcance de hardware muy restringido: los programas `.loom` estan compilados para la Radeon AI PRO R9700; aunque el autor senala que los ficheros del paquete son los mismos en cualquier GPU, no hay mediciones ni garantias de funcionamiento en otros aceleradores o en CUDA.
- Rendimiento no estandarizado: todas las cifras publicadas son evidencia local de desarrollo a 210 W, no valores de DevLab ni resultados estandar; el autor advierte que numeros anteriores a otros limites de potencia no son comparables.
- Contexto nativo vs. servido: aunque el modelo declara 1.048.576 tokens nativos, el paquete solo sirve hasta 174.080 tokens por peticion en el preset `full` con el presupuesto de 34 GB, y 262.144 en `text`/`vision`; el contexto completo no es alcanzable en este despliegue.
- Idiomas soportados no documentados: la metainformacion de Hugging Face indica "no disponibles", por lo que no hay garantia de cobertura multilingue mas alla de lo que ofrezca el modelo base.
- Arquitectura interna, datos de entrenamiento, sesgos y tasas de alucinacion no documentados en la informacion disponible; no pueden evaluarse desde esta ficha.
- Repositorio con tamano de 0,0 GB y 0 likes: conviene verificar que los artefactos se descargan correctamente con `loom-fetch` antes de desplegar, dado que no hay evidencia de uso de terceros.
- Coste de CPU por espera activa: el ajuste `completion_spin_ns=4294967295` consume CPU mientras la GPU trabaja; en maquinas con CPU limitada puede afectar a la concurrencia real.
- Compatibilidad de licencia: la licencia MIT se declara en el paquete, pero la licencia del checkpoint base no aparece en la informacion proporcionada; para uso comercial conviene verificar la del modelo `meta-models/Muse-Glimmer-1.5-30B-GGUF`.
- Tool calling, function calling y uso en agentes no estan documentados; no deben asumirse en produccion sin validacion.
- El paquete depende de una version concreta del runtime (`hrx-loom[hf]==0.3.0`) y de la rama main de `loom-skills` (commit `115655e4`); cambios de version pueden alterar el comportamiento de los kernels.

## Enlaces
- Repositorio Hugging Face del paquete: https://huggingface.co/AdamAlgaert/Muse-Glimmer-1.5-30B-GGUF-loom
- Modelo base GGUF: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-GGUF
- Runtime Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- Flujo de trabajo loom-skills: https://github.com/loom-fun/loom-skills
- Sitio del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/
- Mediciones locales de rendimiento: PERFORMANCE_LOCAL.md y PERFORMANCE_LOCAL.json, referenciados en la model card dentro del repositorio.
