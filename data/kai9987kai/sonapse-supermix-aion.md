# Kai9987kai/SONAPSE-SUPERMIX-AION

## Resumen

SONAPSE-SUPERMIX-AION (v0.1.0) es un proyecto de investigacion de Kai William Piper (Kai9987kai) orientado al estudio de computacion neuronal adaptativa con prioridad de CPU. No es un modelo de lenguaje generativo convencional, sino una familia de artefactos compactos (desde 847 bytes hasta 2 MB empaquetados) que investigan mecanismos como un metacontrolador contrafactual (AION-CORE), filtrado sensorial bayesiano multi-hipotesis (AION-SENTINEL v3), comunicacion K/V compartida entre capas inspirada en materia blanca (AION-AXON), copia contextual por punteros y geometria de arboles metricos (AION-RHIZOME) y enrutamiento simbolico determinista (AION-AXIOM).

El modelo se distribuye en seis niveles de exportacion (AION-SEED, NANO, MICRO, CORE, PRIME y ATLAS) con formatos de cuantizacion propietarios (PIC2_ASCENT_v2_INT3, PICO_v1_RowINT4_FP16Bias, PROMPK01_INT4_INT8, PROMPK01_INT8_Multimodal_AXON y variantes con bancos de especialistas). El nivel mas grande, AION-ATLAS, ocupa 2.042.112 bytes empaquetados con un techo de 33.554.432 bytes.

El propio autor advierte que los niveles compactos son especialistas de investigacion acotados para navegacion parcialmente observable, percepcion compacta, generacion de microactivos y enrutamiento simbolico exacto, y que no proporcionan capacidades de LLM de proposito general sin restricciones. El repositorio de Hugging Face tiene 0 descargas y 0 likes en el momento de la consulta, con un tamano de 0.0 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Neuro-simbolica adaptativa con metacontrolador contrafactual, filtrado bayesiano multi-hipotesis y comunicacion K/V compartida entre capas (no es un transformer estandar) |
| Parametros totales | No disponible (empaquetado en bytes: desde 847 B en AION-SEED hasta 2.042.112 B en AION-ATLAS) |
| Parametros activos | No disponible (bancos de especialistas con cache LRU-1 y LRU-2 en niveles superiores) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | PIC2_ASCENT_v2_INT3, PICO_v1_RowINT4_FP16Bias, PROMPK01_INT4_INT8, PROMPK01_INT8_Multimodal_AXON, PROMPK01_5Specialist_Bank, PROMPK01_DiskBacked_12Specialist_Bank |
| Idiomas soportados | No disponible |
| Licencia | MIT (con avisos de terceros Apache-2.0, CC0-1.0 y CC-BY-4.0 en NOTICE) |
| Formato de pesos | Formatos propietarios empaquetados (PIC2, PICO, PROMPK01); ejecucion C99, Win32-mmap y WebAssembly |

## Arquitectura y entrenamiento

La arquitectura es un sistema neuro-simbolico modular con prioridad de CPU, no un transformer denso ni un MoE convencional. Se compone de subsistemas especializados: AION-CORE actua como metacontrolador contrafactual que decide la computacion adaptativa; AION-SENTINEL v3 implementa filtrado sensorial bayesiano multi-hipotesis; AION-AXON comparte claves y valores entre capas imitando la conectividad de la materia blanca; AION-RHIZOME gestiona copia contextual por punteros y geometria de arboles metricos; AION-BIOGENESIS aporta motivos de circuitos biologicos reversibles; AION-NANOFORGE contiene VAEs generativos ultracompactos y sprites SPADE condicionales; AION-AXIOM realiza enrutamiento simbolico determinista; AION-STREAM-X empaqueta ejecucion en C99, Win32-mmap y WebAssembly; y AION-NEXUS gobierna recibos empiricos.

No se detalla en la informacion disponible el volumen de tokens de entrenamiento, la composicion del dataset ni si se emplearon RLHF o DPO. Los resultados experimentales publicados incluyen el piloto E01 (5 semillas x 256 episodios) donde AION_LearnedValue alcanzo 65,78% ± 5,58% de exito en corrupcion mixta con 478.610 MACs por episodio, superando a controles neuronales y adaptativos emparejados en parametros (B1_GRU 61,64%, B2_Transformer 57,97%, B4_LearnedMoE 61,72%, B6_ParticleFilter 63,28%, B7_WhiteMatterNoMeta 63,36%) usando 69,12% menos computo que B3_StaticEnsemble, pero por detras de este ultimo (93,83% ± 0,33%). El experimento E02 mostro 0,0 pp de regresion limpia (83,0%), +4,09 pp de mejora media sobre EgoConsensus v2 en regimenes corruptos y 86,0% de recuperacion reversible de ruido en rafaga (0,0% para v2). El experimento E13 verifico paridad nativa entre C99 (S1-S4) y WASM (S6) con 600/600 acciones greedy coincidentes sobre 4 trazas congeladas y error maximo de logit inferior a 1e-5.

## Capacidades

- Navegacion parcialmente observable y control contrafactual en entornos con corrupcion sensorial.
- Filtrado sensorial bayesiano multi-hipotesis con recuperacion de ruido en rafaga reversible.
- Percepcion compacta y generacion de microactivos (VAEs ultracompactos y sprites SPADE condicionales).
- Enrutamiento simbolico determinista (AION-AXIOM) para tareas de clasificacion exacta.
- Copia contextual por punteros y razonamiento geometrico sobre arboles metricos.
- Ejecucion nativa multiplataforma: C99, Win32-mmap y WebAssembly con paridad verificada.
- Gobernanza de recibos empiricos y verificacion de integridad SHA-256.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso general: no disponible como capacidad de LLM; el metacontrolador opera sobre tareas acotadas.
- Capacidades multilingues: no disponible.
- Capacidades especiales: modo thinking, vision o audio no disponibles.

## Casos de uso

- Robotica de navegacion en entornos parcialmente observables: AION-CORE y AION-SENTINEL pueden desplegarse en el nivel AION-MICRO (19.712 B empaquetados, heap de 67.872 B con LRU-1) para control reactivo en microcontroladores con RAM limitada, donde un LLM no cabria.
- Percepcion embebida con corrupcion sensorial: el filtrado bayesiano multi-hipotesis de AION-SENTINEL v3 ofrece 86,0% de recuperacion ante ruido en rafaga reversible, adecuado para sensores industriales con interferencias intermitentes.
- Generacion de microactivos en pipelines de juego o simulacion: AION-NANOFORGE produce sprites SPADE condicionales y VAEs ultracompactos que caben en el nivel AION-NANO (4.918 B), util para prototipado rapido en entornos con recursos restringidos.
- Enrutamiento simbolico exacto en sistemas de reglas: AION-AXIOM permite clasificacion determinista sin inferencia neuronal, apropiado para validacion de configuraciones o despacho de comandos donde la reproducibilidad es critica.
- Despliegue en WebAssembly para demos interactivas: AION-STREAM-X con paridad WASM verificada (600/600 acciones coincidentes con C99) permite ejecutar los niveles compactos en navegador sin backend.
- Investigacion reproducible en computacion adaptativa: los recibos empiricos de AION-NEXUS y las comprobaciones SHA-256 permiten replicar los experimentos E01-E21 en laboratorio, incluyendo resultados negativos preservados (E08, E18 cuarentenado, NR-PROM-001/003).
- Prototipado de control con presupuesto de computo ajustado: AION_LearnedValue logra 65,78% de exito con 478.610 MACs por episodio, 69,12% menos computo que un ensemble estatico, adecuado para sistemas donde el consumo energetico es la restriccion principal.

## Benchmarks y rendimiento

| Experimento | Metrica | Resultado |
|---|---|---|
| E01 (5 semillas x 256 episodios) | Exito en corrupcion mixta, AION_LearnedValue | 65,78% ± 5,58% (478.610 MACs/ep) |
| E01 | B1_GRU (control) | 61,64% |
| E01 | B2_Transformer (control) | 57,97% |
| E01 | B4_LearnedMoE (control) | 61,72% |
| E01 | B6_ParticleFilter (control) | 63,28% |
| E01 | B7_WhiteMatterNoMeta (control) | 63,36% |
| E01 | B3_StaticEnsemble (control) | 93,83% ± 0,33% |
| E02 (AION-SENTINEL v3) | Regresion limpia | 0,0 pp (83,0%) |
| E02 | Mejora sobre EgoConsensus v2 en regimenes corruptos | +4,09 pp |
| E02 | Recuperacion de ruido en rafaga | 86,0% (v2: 0,0%) |
| E08 (R-CNS-006) | Memoria de secuencia, conectoma biologico estatico | 48,0% (GRU: 100,0%) |
| E13 | Paridad C99/WASM, acciones greedy | 600/600 coincidentes |
| E13 | Error maximo de logit (S2-S4, S6) | < 1e-5 (teacher S1_FP32: 1,144e-5) |
| E20 (N=640) | Recuperacion de registros secundarios, AION congelado | 0 (559/640, empata con ocr_only) |

No se han publicado resultados en benchmarks estandar de LLM (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no aplica en el sentido convencional; los niveles compactos se ejecutan en CPU con huella de memoria desde 0 B de heap (AION-SEED y AION-NANO via CreateFileMappingW) hasta 1.414.672 B (AION-ATLAS con LRU-2).
- GPU recomendadas: no disponibles; el diseno es CPU-first.
- Cabe en GPU consumer: si, en cualquier GPU moderna, dado el tamano inferior a 2,1 MB empaquetados; tambien cabe en microcontroladores y navegador via WASM.
- Opciones de despliegue: ejecucion nativa C99, Win32-mmap, WebAssembly (AION-STREAM-X), y verificacion via `python -m aion verify` en un checkout del repositorio fuente. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles como cifras absolutas; E13 reporta mayor latencia empaquetada a cambio de menor RAM (0 B de heap en S4).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SONAPSE-SUPERMIX-AION | No disponible (847 B - 2,1 MB empaquetados) | No disponible | 65,78% en E01 (por detras de B3_StaticEnsemble 93,83%) | MIT | Hugging Face (0 descargas) |
| B1_GRU (control interno) | Emparejado en parametros | No disponible | 61,64% en E01 | No disponible | Solo en el paper |
| B2_Transformer (control interno) | Emparejado en parametros | No disponible | 57,97% en E01 | No disponible | Solo en el paper |
| B3_StaticEnsemble (control interno) | No disponible | No disponible | 93,83% en E01 | No disponible | Solo en el paper |

No se identifican modelos publicos comparables de la misma categoria (computacion adaptativa neuro-simbolica CPU-first en el rango de kilobytes) en la informacion disponible.

## Limitaciones y advertencias

- El autor advierte explicitamente que los niveles compactos son especialistas de investigacion acotados y no proporcionan capacidades de LLM de proposito general sin restricciones.
- AION_LearnedValue queda por detras de B3_StaticEnsemble en el piloto E01 (65,78% frente a 93,83%), y todas las promociones por defecto permanecen como PROPOSED_NOT_PROMOTED.
- El conectoma biologico estatico (E08) obtuvo 48,0% frente a 100,0% de un GRU en memoria de secuencia; la cuantizacion matrix-INT4 colapso la fidelidad de politica y generativa.
- El experimento E18 de transferencia entre dominios esta en cuarentena por ser simulacion ilustrativa; en el E20 ejecutable el AION congelado no recupero registros secundarios (0 de 640).
- Los exports iniciales E17 de AION-CORE y AION-PRIME registraron advertencias de underflow de escala f16 en filas de pesos cero o minusculas; se reconstruyeron con scale-floor determinista.
- El artefacto upstream `model_sub5kb.pico` (823a94f9...) se omite intencionadamente por una discrepancia de hash en la seccion 9.1 del paper upstream (0003711d...).
- Riesgo de alucinacion: no aplica en el sentido de LLM, pero el sistema no esta disenado para generacion abierta de texto.
- Sesgos conocidos: no documentados en la informacion disponible.
- Restricciones de licencia: MIT permite uso comercial, pero deben preservarse los avisos de terceros (Apache-2.0, CC0-1.0, CC-BY-4.0) en NOTICE.
- Repositorio con 0 descargas y 0 likes; madurez y soporte comunitario no verificables.
- Idiomas soportados no documentados.

## Enlaces

- Hugging Face: https://huggingface.co/Kai9987kai/SONAPSE-SUPERMIX-AION
- Repositorio fuente: https://github.com/kai9987kai/SONAPSE-SUPERMIX-AION
- Guia de verificacion externa: reports/EXTERNAL_VERIFICATION_GUIDE.md (dentro del repositorio fuente)
- Recibos empiricos: evidence/E21_quantization_scale_floor.json, E03_incremental_parity_recheck.json, E18_cross_domain_transfer.json (dentro del repositorio fuente)
