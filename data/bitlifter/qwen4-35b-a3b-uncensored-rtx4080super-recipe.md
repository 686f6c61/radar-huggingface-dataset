# bitlifter/Qwen4-35B-A3B-Uncensored-RTX4080Super-Recipe

## Resumen

Qwen4-35B-A3B-Uncensored-RTX4080Super-Recipe es un paquete de despliegue publicado por el usuario bitlifter en Hugging Face, no un modelo nuevo. Se trata de un mirror del README de una receta de inferencia que acompaña al modelo base OpenUncensored/Qwen4-35B-A3B-Uncensored-GGUF, una variante sin censura del modelo Qwen4-35B-A3B. La receta documenta cómo servir ese modelo en cuantización Q4_K_M sobre una única GPU RTX 4080 Super de 16 GB usando el motor de inferencia Strata.

El modelo subyacente es un mixture-of-experts de aproximadamente 35 mil millones de parámetros totales con unos 3 mil millones activos por token, lo que permite que el pool de expertos resida en RAM del host mientras la GPU gestiona la atención y las capas densas. La receta reporta velocidades de decodificación de en torno a 157 tokens por segundo en chat en solitario y unos 135 tokens por segundo a 74K de contexto, con dos ranuras paralelas de 131.072 tokens cada una y visión habilitada, todo dentro de unos 11 GB de VRAM.

La relevancia de esta ficha es doble: por un lado documenta un caso práctico de servir un MoE grande en hardware de consumo mediante streaming de expertos desde RAM; por otro, advierte de que la página de Hugging Face es solo un espejo del README, y que el paquete desplegable real (configuraciones, script de preflight, cliente de benchmark y prompt de instalación para agentes) vive en un repositorio de GitHub externo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts (MoE) transformer; motor de inferencia Strata 0.2.29 con motor q4-lite fijado a 0.1.74 |
| Parametros totales | ~35B (según la receta; no se detalla en la model card) |
| Parametros activos | ~3B por token (según la receta) |
| Longitud de contexto | 131.072 tokens por ranura, 2 ranuras en paralelo (262.144 tokens agregados); las peticiones que exceden la ventana se rechazan con HTTP 400, nunca se truncan |
| Tipos de cuantizacion | Q4_K_M (GGUF); el motor q4-lite sugiere un formato de cuantización propio del motor Strata |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (tag gguf); el paquete incluye ficheros de configuración y assets preparados |

## Arquitectura y entrenamiento

El modelo base es un mixture-of-experts de aproximadamente 35B parámetros totales con unos 3B activos por token. La receta no documenta el proceso de entrenamiento del modelo base (número de tokens, composición del dataset, si hubo RLHF o DPO), ni detalles de la arquitectura más allá de su naturaleza MoE. Tampoco se especifica la variante exacta de Qwen4 sobre la que se construye la versión sin censura.

La innovación técnica destacable no está en el modelo sino en la configuración de despliegue: el pool de expertos se mantiene en RAM del host (unos 42 GiB de RSS del proceso del motor) y se transmiten bajo demanda a la GPU, de modo que solo las capas densas y la atención ocupan VRAM. La receta fija versiones concretas del motor (Strata 0.2.29, Control 0.1.78, q4-lite 0.1.74) y advierte de que el pin importa. Incluye además un script de preflight que comprueba ancho de banda de RAM, generación de PCIe y otros factores que afectan al rendimiento, y documenta en GRAVEYARD.md las variantes descartadas.

## Capacidades

- Generación de texto y conversación multi-turno con contexto muy largo (131K tokens por ranura).
- Razonamiento y matemáticas: la receta reporta GSM8K de 0,868 con puntuación generativa.
- Generación de código: HumanEval pass@1 de 0,8293 con puntuación generativa.
- Entrada de visión: la configuración habilita entrada de imágenes según la receta.
- Concurrencia: dos ranuras paralelas con agregado de ~104 tok/s en las pruebas.
- Variante sin censura: el modelo base está etiquetado como "Uncensored", lo que implica ausencia de las capas de rechazo habituales.
- No se documenta soporte de tool calling ni de razonamiento agéntico multi-paso en la información disponible.
- Capacidades multilingües: no disponible.

## Casos de uso

- Asistente conversacional local con contexto largo: con 131K tokens por ranura se pueden mantener conversaciones multi-turno con documentos extensos adjuntos sin truncamiento, y la configuración rechaza explícitamente peticiones fuera de ventana en lugar de recortarlas.
- Servicio de chat con dos usuarios concurrentes: la configuración con `--parallel 2` mantiene dos ranuras activas a ~57 y ~47 tok/s, adecuada para un pequeño equipo o uso personal compartido.
- Análisis de documentos largos con visión: la entrada de imágenes junto con el contexto extendido permite procesar capturas, diagramas o documentos escaneados en la misma sesión.
- Generación de código en local: los resultados de HumanEval (0,8293 pass@1) y la velocidad de decodificación permiten usar el modelo como asistente de programación en un flujo de trabajo individual, sin depender de APIs externas.
- Investigación sobre MoE y streaming de expertos: el paquete documenta metodología de benchmark reproducible (bench/BENCH.md) y un cliente ejecutable, útil para quien quiera reproducir o refutar los números.
- Despliegue en hardware de consumo: con 16 GB de VRAM y 64 GB de RAM de host se puede servir un modelo de ~35B, un caso de uso relevante para laboratorios con presupuesto limitado.
- Evaluación de modelos sin censura: para investigadores que necesitan estudiar el comportamiento de modelos sin capas de rechazo en entornos controlados.

## Benchmarks y rendimiento

Los datos provienen de la receta y se midieron en la máquina de referencia descrita en la model card. Las cifras de capacidad son de puntuación generativa, no de loglikelihood, y la propia receta advierte que no deben compararse con números de loglikelihood de otras configuraciones.

| Metrica | Resultado | Condiciones |
|---|---|---|
| Decodificación en chat en solitario | ~157 tok/s (± ~9) | Servidor de producción, temperatura 0, prefijo de sistema de ~15K tokens |
| Decodificación en chat (A/B controlado) | 132–148 tok/s | Temperatura 0, prefijo de ~9,3K tokens, 8 turnos de seguimiento de 192 tokens |
| Decodificación a ~74K de contexto | ~135 tok/s | Servidor de producción |
| Decodificación a 45K / 69K / 91K | 138 / 131 / 128 tok/s | Turnos de seguimiento en profundidad |
| Concurrencia de dos flujos | ~57 + ~47 tok/s (~104 agregado) | `--parallel 2`, ambas ranuras activas |
| GSM8K | 0,868 | Puntuación generativa |
| HumanEval pass@1 | 0,8293 | Puntuación generativa |
| VRAM en reposo / pico | ~10,9 GB / ~11,0 GB | De 16.376 MiB totales, ~5,4 GB de margen |

No se han publicado resultados de MMLU, ARC ni otros benchmarks en la información disponible.

## Requisitos de hardware

- GPU: RTX 4080 Super de 16 GB (Ada, SM89). Otras tarjetas Ada de 16 GB deberían funcionar con resultados inferiores; por debajo de 16 GB esta configuración no cabe.
- RAM de host: 64 GB, requisito funcional y no de confort, porque el pool de expertos reside en RAM (unos 42 GiB de RSS del proceso del motor).
- CPU: la máquina de referencia es un HP Z8 G4 con 2× Intel Xeon Gold 6144 a 3,50 GHz (16 núcleos / 32 hilos, 2 nodos NUMA); la receta indica que una CPU de escritorio moderna con RAM rápida también sirve. Lo que importa es el ancho de banda de RAM y la generación de PCIe hacia la GPU.
- RAM total de la máquina de referencia: 184 GiB DDR4-2666 ECC RDIMM (23 de 24 ranuras pobladas; una RDIMM falló y se retiró).
- Disco: al menos 150 GB libres para ficheros del modelo, assets preparados y packs.
- Sistema operativo: Ubuntu 24.04 (22.04 también debería funcionar), en un contenedor LXC sobre Proxmox VE 9.3.1 con GPU passthrough.
- Fijación NUMA: las CPUs y memoria del contenedor se fijan al nodo NUMA 0, el del socket de la GPU.
- Software: Strata 0.2.29 con el motor q4-lite fijado a 0.1.74; el pin es relevante según la receta.
- Opciones de despliegue: el paquete está diseñado para el motor Strata; no se documentan opciones para vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput: los valores medidos se recogen en la tabla de benchmarks; no se documentan latencias de primer token.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos alternativos en la información proporcionada, por lo que no es posible establecer una comparativa rigurosa. Como referencia cualitativa, el modelo base pertenece a la familia Qwen4 en su variante MoE de ~35B con ~3B activos, y la receta lo compara implícitamente con "resultados publicados para esta combinación de modelo y tarjeta", sin nombrar alternativas concretas.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored (esta receta) | ~35B totales, ~3B activos | 131K por ranura × 2 | no disponible | GGUF vía Hugging Face y GitHub |
| Alternativas | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La página de Hugging Face es solo un mirror del README; el paquete desplegable real está en GitHub y puede cambiar de forma independiente a esta ficha.
- La licencia no está declarada en la información disponible, lo que impide determinar si el uso comercial está permitido. Verificar antes de cualquier despliegue en producción.
- El modelo base está etiquetado como "Uncensored": carece de las capas de rechazo habituales y puede generar contenido inapropiado, ofensivo o peligroso. Requiere filtros y políticas de uso adicionales en producción.
- No se documentan sesgos conocidos, tasas de alucinación ni evaluación de seguridad en la información disponible.
- Idiomas soportados no disponibles; no se puede confirmar el rendimiento multilingüe.
- La configuración depende de versiones fijadas del motor Strata y del motor q4-lite; actualizar sin medir puede degradar el rendimiento o romper la receta.
- Los números de rendimiento se midieron en una máquina de referencia concreta con una RDIMM menos de lo previsto (un canal de memoria del socket de la GPU sin poblar); en otro hardware los resultados diferirán.
- Las cifras de GSM8K y HumanEval son de puntuación generativa y la receta advierte explícitamente que las sondas de loglikelihood se comportan de forma degenerada en esta combinación de modelo y motor, por lo que no son comparables con números de otros setups.
- El requisito de 64 GB de RAM de host es funcional: por debajo de esa cifra el pool de expertos no cabe y el despliegue no funciona.
- No se documenta soporte de tool calling ni de agentes multi-paso, lo que limita su uso en pipelines agénticos.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que la receta no ha sido validada por la comunidad.

## Enlaces

- Página de Hugging Face: https://huggingface.co/bitlifter/Qwen4-35B-A3B-Uncensored-RTX4080Super-Recipe
- Repositorio GitHub de la receta: https://github.com/bitlifter/qwen4-35b-a3b-uncensored-4080super-recipe
- Modelo base en Hugging Face: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored-GGUF
- Artículo de Five Nines Life, Parte 1 (blog/part-1.md): referenciado en el README, sin URL directa en la información disponible
- Documentación de benchmark (bench/BENCH.md): referenciada en el README, sin URL directa en la información disponible
- Variantes descartadas (GRAVEYARD.md): referenciado en el README, sin URL directa en la información disponible
- Procedencia y versiones fijadas (PROVENANCE.md): referenciado en el README, sin URL directa en la información disponible
- Prompt de instalación para agentes (INSTALL-PROMPT.md): referenciado en el README, sin URL directa en la información disponible
