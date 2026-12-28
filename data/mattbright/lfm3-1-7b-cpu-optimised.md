# MattBright/LFM3-1.7B-CPU-optimised

## Resumen

LFM3-1.7B-CPU-optimised es una conversión a GGUF del modelo LiquidAI LFM3-1.7B, publicada por MattBright, orientada a la inferencia en CPU sobre equipos modestos. El repositorio no contiene pesos reentrenados ni ajuste fino: se limita a sustituir la cabeza de salida original por una cabeza cuantizada en Q4_0, manteniendo intactos el embedding de entrada en Q6_K y el resto de tensores del modelo base. El resultado es un único archivo de unos 1,20 GB (repositorio completo de 1,2 GB) con 1.990.945.600 parámetros en metadatos.

La publicación incluye además una receta reproducible para Linux x86-64 con AVX2, FMA y F16C que compila llama.cpp con kernels C++ AVX2 modificados, configura la decodificación especulativa DSpark y despliega un agente de código (Pi) contra un servidor local en 127.0.0.1:8090. Es relevante ahora porque demuestra que un modelo de 1,7 B puede superar los 29 tokens/s en decodificación sobre un Intel Core i5-10210U de cuatro núcleos físicos y 31 GiB de RAM, sin GPU.

La ganancia no proviene del GGUF en sí, sino del runtime parcheado: el archivo contiene pesos y metadatos, no los kernels AVX2 ni el código de ejecución. El modelo base es propiedad de LiquidAI y se distribuye bajo licencia lfm1.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Modelo del base LiquidAI/LFM3-1.7B (con ShortConv en el base); no detallada en la información disponible |
| Parámetros totales | 1.990.945.600 |
| Parámetros activos | no disponible |
| Longitud de contexto | 32.768 tokens en la configuración de llama-server de la receta (asignación de 262.144 tokens en los benchmarks) |
| Tipos de cuantización | Q4_0 en la cabeza de salida; Q6_K en el embedding de entrada; claves y valores Q8_0 en runtime |
| Idiomas soportados | no disponible |
| Licencia | lfm1.0 (campo `license: other` en el Hub) |
| Formato de pesos | GGUF (`LFM3-1.7B-QAD-Q4_0-HEAD-Q4_0.gguf`) |

## Arquitectura y entrenamiento

La ficha se refiere a una conversión de cuantización, no a un entrenamiento propio. El autor indica explícitamente que no se ha realizado ningún ajuste fino: todos los tensores del modelo LiquidAI LFM3-1.7B se conservan salvo la cabeza de salida, que se sustituye por una versión cuantizada en Q4_0, mientras el embedding de entrada permanece en Q6_K. El GGUF embebe un aviso de modificación y sus descriptores de tensor y carga de datos son idénticos byte a byte al archivo modificado validado localmente; solo difieren los metadatos descriptivos, verificable mediante `gguf-manifest.json`.

La innovación técnica del repositorio está en el runtime, no en los pesos. Una implementación previa en Blood reescribía el empaquetado Q4_0 y Q6_K, los kernels de matriz, la búsqueda de embedding Q6_K y ShortConv, con exportaciones C-ABI en `liblfm3_blood`, pero ese trabajo no se publica. La versión rápida lo sustituye por kernels C++ AVX2 y se apoya en decodificación especulativa DSpark con hasta tres propuestas por paso, flash attention, Q8_0 para claves y valores, cuatro hilos y una única ranura de servidor. El parche requiere un build de llama.cpp con soporte para LFM3.

## Capacidades

- Generación de texto y modo conversacional (etiqueta `conversational` en el Hub).
- Ejecución de tareas de código y shell mediante el agente Pi, que puede ejecutar comandos y editar archivos.
- Uso como servidor compatible con endpoints mediante `llama-server` con `--jinja`.
- Decodificación especulativa con borrador DSpark opcional para acelerar la generación.
- Inferencia en CPU pura sobre x86-64 con AVX2, FMA y F16C, con OpenMP.
- Capacidades multilingües, visión, audio, tool calling, agentes y razonamiento multi-paso: no disponibles en la información proporcionada.

## Casos de uso

- Asistencia de código en portátil sin GPU: sirviendo el GGUF con `llama-server` y conectándole Pi, el modelo edita archivos y ejecuta comandos dentro de un espacio de trabajo, con 26,2 tokens/s en prosa y 32,5 en código en el i5-10210U de referencia.
- Autocompletado y generación de fragmentos sobre portátil en batería: aunque la frecuencia baja el rendimiento, el modelo sigue operando en CPU sin depender de memoria de GPU.
- Prototipado de endpoints locales compatibles con la API de chat: `llama-server --alias lfm3-1.7b --jinja -c 32768` expone un servicio en 127.0.0.1:8090 que puede consumir cualquier cliente HTTP.
- Ajuste fino de la relación calidad/latencia en entornos de 4 a 8 hilos: la tabla de benchmarks permite elegir entre tirar de Q4_0 head o de la QAD original según el presupuesto de cómputo.
- Investigación sobre decodificación especulativa en CPU: la combinación de Q8_0 KV, flash attention y hasta tres propuestas DSpark por paso sirve de referencia reproducible y medible con `llama-bench`.
- Pruebas de agente en entornos aislados: Pi puede ejecutar comandos sin confirmación, por lo que el caso típico es un espacio desechable sin secretos para evaluar flujos de edición de código.
- Validación de integridad de artefactos GGUF: el manifiesto SHA256, el hash del origen y el hash del payload permiten verificar conversiones y comparar variantes.

## Benchmarks y rendimiento

Mediciones del autor sobre Intel Core i5-10210U, cuatro núcleos físicos, 31 GiB de RAM, Linux, solo CPU, con corriente conectada, cuatro hilos, KV en Q8_0, flash attention y hasta tres propuestas DSpark por paso. Ejecuciones individuales de 128 tokens en decodificación especulativa greedy, con asignación de 262.144 tokens y excluyendo el tiempo de prompt:

| Build y objetivo | Borrador | Código (tok/s) | Prosa (tok/s) | Shell (tok/s) |
|---|---|---:|---:|---:|
| Original, QAD original | Desactivado | 17,2 | 17,2 | 17,4 |
| Original, QAD original | DSpark, vocabulario completo | 14,8 | 11,9 | 11,7 |
| Parcheado, QAD original | Desactivado | 19,9 | 20,0 | 19,7 |
| Parcheado, QAD original | DSpark | 29,5 | 23,4 | 22,5 |
| Parcheado, Q4_0 head | Desactivado | 21,2 | 21,1 | 21,1 |
| Parcheado, Q4_0 head | DSpark | 32,5 | 26,2 | 28,2 |

En `llama-bench` pp512, promedio de tres repeticiones: 54,0 tokens/s para el build original con QAD y 126,7 tokens/s para el parcheado con Q4_0 head. En batería, el parcheado con Q4_0 head baja a 67,8 tokens/s en pp512 y DSpark deja de aportar. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM: no aplica, la receta es de inferencia solo CPU; el modelo ocupa unos 2,5 GiB en disco entre archivos (GGUF de 1,20 GB y artefactos auxiliares) más el árbol de código y la compilación.
- CPU: x86-64 Linux con AVX2, FMA y F16C; OpenMP y GCC/G++.
- Memoria: 31 GiB de RAM en la máquina de referencia; la máquina de pruebas tiene 31 GiB disponibles.
- GPU: no se requieren ni se documentan; el GGUF también puede cargarse en otros runtimes de llama.cpp, aunque sin los kernels AVX2 parcheados.
- Despliegue: `llama-server` con `--alias lfm3-1.7b --host 127.0.0.1 --port 8090 --jinja -c 32768`; la receta incluye `scripts/install.sh`, `scripts/pi-lfm3` y `scripts/launch_lfm3.sh --port 8091`.
- Latencia y throughput: 29,0 tokens/s promedio en decodificación por defecto; 32,5/26,2/28,2 tokens/s con Q4_0 head y DSpark en código/prosa/shell; pp512 de 126,7 tokens/s parcheado frente a 54,0 original.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento relevante | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| MattBright/LFM3-1.7B-CPU-optimised | 1.990.945.600 | 32.768 | Hasta 32,5 tok/s en decodificación en CPU i5-10210U con parche AVX2 y DSpark | lfm1.0 | GGUF en Hugging Face, 1,2 GB |
| LiquidAI/LFM3-1.7B (modelo base) | 1,7 B | no disponible | 17,2 tok/s en decodificación con build original en la misma máquina | lfm1.0 | Hugging Face, pesos originales |
| Otros builds GGUF de LFM3 para llama.cpp | no disponible | no disponible | no disponible | lfm1.0 | no disponible |

## Limitaciones y advertencias

- El GGUF no incluye las optimizaciones de runtime: las cifras de rendimiento solo aplican al build C++ parcheado con AVX2 y a la configuración DSpark de la receta.
- El trabajo experimental en Blood no está incluido en este repositorio; no es posible reproducirlo a partir de lo publicado.
- Sin resultados de calidad publicados: no hay evaluación de MMLU, HumanEval ni similares para confirmar que la cabeza Q4_0 no degrade frente a la QAD original.
- Sesgos conocidos: no disponibles.
- Riesgo de alucinación: no cuantificado en la información disponible.
- Idiomas soportados: no disponibles; aunque el modelo base sea conversacional, el repositorio no declara cobertura lingüística.
- Restricciones de licencia: lfm1.0 con `license: other`; deben leerse los términos del modelo base y del archivo NOTICE antes de descargar y de usar comercialmente.
- Plataforma: la receta está restringida a x86-64 Linux con AVX2, FMA y F16C; no se documenta ARM ni macOS.
- Seguridad operativa: Pi puede ejecutar comandos y editar archivos sin confirmación; su directorio de configuración no aísla comandos, por lo que conviene usar espacios de trabajo desechables sin secretos y revisar instrucciones y extensiones antes de abrir repositorios no confiables.
- El wrapper mantiene activo el servidor local, que no tiene autenticación: hay que emplear puertos libres y de confianza.
- El rendimiento depende de la frecuencia y la refrigeración del CPU; en batería cae a 67,8 tokens/s en pp512 y DSpark pierde ventaja.
- La primera tarea arranca el servidor en segundo plano; los logs van a `$XDG_STATE_HOME/lfm3-local-PORT.log` (por defecto `~/.local/state`) y Pi reescribe `models.json` en `~/.local/share/lfm3-pi`.
- La conversión no ha pasado por ajuste fino ni evaluaciones propias del autor del repositorio; cualquier validación de calidad debe realizarla el usuario.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/MattBright/LFM3-1.7B-CPU-optimised
- GGUF directo: https://huggingface.co/MattBright/LFM3-1.7B-CPU-optimised/resolve/main/LFM3-1.7B-QAD-Q4_0-HEAD-Q4_0.gguf
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Agente Pi: https://pi.dev/
- CLI de Hugging Face: https://huggingface.co/docs/huggingface_hub/guides/cli
- Manifiesto GGUF: gguf-manifest.json (en el repositorio)
- Aviso de procedencia y licencia: NOTICE (en el repositorio)
