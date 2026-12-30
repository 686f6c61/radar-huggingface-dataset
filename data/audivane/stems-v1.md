# Audivane/stems-v1

## Resumen

Audivane Stems 1.0 (`Audivane/stems-v1`) es un conjunto de tres modelos de separación de fuentes musicales (stem separation) publicados por Audivane para audio estéreo a 44,1 kHz. Cada modelo predice seis stems (`drums`, `bass`, `vocals`, `guitar`, `piano`, `other`) o cuatro stems (`drums`, `bass`, `vocals`, `other`, plegando los tres restantes en `other`). El objetivo es la separación de mezclas musicales en tiempo real o casi real, con latencias de una sola trama de 128 muestras.

Se ofrecen tres niveles: Small (978.303 parámetros), Medium (6.409.335 parámetros) y Quality (6.409.463 parámetros). Small y Medium son causales y permiten streaming con 2,90 ms de latencia; Quality añade 7 hops de lookahead antes del decodificador conjunto, elevando la latencia a 23,22 ms. Es relevante ahora porque permite ejecutar separación de stems con calidad cercana a modelos offline muy superiores en tamaño, en navegador o en CPU, con pesos de 5,65 MB a 27,38 MB.

La arquitectura es propia (`R48BZS`, `R48BZ`, `R48B`), basada en bloques residuales dilatados causales con mezcla entre bandas y un decodificador conjunto con estado recurrente. Los pesos se distribuyen en formato binario propietario (`weights.bin` en float32 little-endian), no en safetensors ni GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal propia (`R48BZS` / `R48BZ` / `R48B`): 8 bloques residuales dilatados causales con mezcla entre bandas y decodificador conjunto multistem con estado recurrente y atención entre stems y grupos de frecuencia |
| Parametros totales | Small: 978.303; Medium: 6.409.335; Quality: 6.409.463 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; ventana de procesado en tiempo real con estado recurrente. Pequeño historial variable en entrenamiento (prefijos variables) |
| Tipos de cuantizacion | No disponible; los pesos se publican en float32 (little-endian) |
| Idiomas soportados | No disponible (modelo de audio, independiente del idioma) |
| Licencia | No disponible |
| Formato de pesos | `weights.bin` (float32 little-endian) con manifiesto `model.json` y sumas de verificación `SHA256SUMS`; no safetensors ni GGUF |

## Arquitectura y entrenamiento

Cada modelo analiza audio estéreo a 44,1 kHz en hops de 128 muestras, usando FFT de 2.048 y 4.096 puntos agrupadas en 32 bandas de frecuencia y 128 regiones de máscara. Ocho bloques residuales dilatados causales con mezcla entre bandas alimentan un decodificador conjunto de 6 stems con estado recurrente, atención entre stems y grupos de frecuencia, y máscaras de ratio complejo acotadas. Las variantes difieren en anchura: Small usa un tronco de 40 canales (proyecciones compartidas por 4 bandas), tokens de stem de 24 dimensiones y estado recurrente de 8 sobre 40 canales; Medium usa 64 canales con proyecciones por banda, tokens de 48 dimensiones y estado recurrente de 24 sobre 64 canales; Quality mantiene las anchuras de Medium y añade 7 hops de lookahead antes del decodificador conjunto (8 hops totales).

Los tres se entrenaron desde cero en float32 sobre extractos estéreo de 2 segundos a 44,1 kHz con prefijos variables de historial, procedentes de MUSDB18, MoisesDB, Mixing Secrets, MedleyDB, Slakh, pares de omisión construidos y extractos etiquetados por modelo profesor. Las etiquetas parciales de 4 stems supervisan la suma plegada de 4 stems y las etiquetas completas de 6 stems supervisan todos los stems, con penalización de silencio en stems ausentes. El entrenamiento usó Muon y Adam, warmup de 300 pasos, decaimiento coseno de 40.000 pasos desde el paso 24.000 y pesos EMA. Small se exportó desde el paso 18.250; Medium y Quality desde el paso 25.000.

## Capacidades

- Separación de fuentes musicales en 6 stems (`drums`, `bass`, `vocals`, `guitar`, `piano`, `other`) o en 4 stems plegando guitarra, piano y otros en `other`.
- Procesado estéreo a 44,1 kHz en float32 con salida de arrays estéreo de la misma longitud que la entrada.
- Streaming de baja latencia: 128 muestras (2,90 ms) en Small y Medium; 1.024 muestras (23,22 ms) en Quality por el lookahead de 7 hops.
- Separación offline mediante el paquete Python `audivane-stems`, que compensa automáticamente la latencia del modelo.
- Ejecución en navegador mediante las demos de Audivane y en Audivane DSP 0.15 mediante importación de carpeta.
- No soporta generación de texto, visión, tool calling, agentes ni capacidades multilingües.

## Casos de uso

- Karaoke y extracción de voz: usar el stem `vocals` para aislar la pista vocal de una mezcla y generar versiones instrumentales con el resto de stems; los 2,90 ms de latencia de Small permiten monitorización en vivo.
- Separación offline de biblioteca musical: procesar ficheros WAV con `audivane-stems` y el tier Quality para obtener seis pistas en float32, útil para remezclas, másters alternativos o edición por stems.
- Producción musical en navegador: las demos de Audivane procesan el audio en el cliente, lo que permite extraer stems sin subir la pista a un servidor y con pesos de 5,65 MB (Small).
- Aplicaciones de DJ en tiempo real: con Small o Medium y 128 muestras de hop se puede separar la línea de bajo o la voz de una mezcla durante la reproducción para aplicar efectos o filtrar componentes.
- Análisis musicológico y datasets: generar etiquetas de actividad por stem (el modelo aplica penalización de silencio en stems ausentes) para estudios de instrumentación o para construir conjuntos de entrenamiento derivados.
- Integración en DAW o herramienta DSP de escritorio: importar la carpeta de un tier (`model.json`, `weights.bin`, `SHA256SUMS`) en Audivane DSP 0.15 para separación dentro del flujo de trabajo, verificando la integridad con `sha256sum -c SHA256SUMS`.
- Prototipado en CPU: con 978.303 parámetros y 6,41 M de MACs por hop, Small es adecuado para pruebas en máquinas sin GPU o para validar pipelines de separación antes de escalar a Medium o Quality.

## Benchmarks y rendimiento

Diagnóstico MUSDB18-HQ a cuatro stems (50 canciones, 12 segundos centrales de extractos de 24 segundos, media de medianas activas para drums, bass, vocals y Other):

| Modelo | SDR (dB) |
|---|---:|
| Small (`R48BZS`) | 4,652 |
| Medium (`R48BZ`) | 4,849 |
| Quality (`R48B`) | 5,109 |
| StemGenRT 0.7 (referencia) | 4,632 |
| DeFormer-S offline (referencia) | 9,684 |

SDR estéreo interno sobre un conjunto de desarrollo de 75 mezclas (57 mezclas de biblioteca y 18 mezclas registradas de desarrollo), calculando medianas por stem en mezclas donde el stem está activo:

| Tier | SDR 4 stems (dB) | SDR 6 stems (dB) |
|---|---:|---:|
| Small | 5,769 | 3,781 |
| Medium | 6,294 | 3,972 |
| Quality | 6,624 | 4,242 |

Las métricas del conjunto interno se usaron para seleccionar checkpoints y algunos materiales de evaluación pudieron estar presentes en entrenamiento, por lo que deben interpretarse como diagnósticos de desarrollo, no como evaluación limpia.

## Requisitos de hardware

- VRAM estimada: no se publica, pero los pesos ocupan 5,65 MB (Small) y 27,38 MB (Medium y Quality) en float32, más búferes espectrales fijos; la memoria de trabajo es del orden de decenas de MB.
- GPU recomendadas: no hay requisitos específicos más allá de soportar inferencia en float32; el tamaño de los modelos permite ejecutarlos en cualquier GPU consumer (RTX 4090, RTX 3060, GPUs integradas) o en CPU.
- Ejecución en GPU consumer: sí, los tres tiers caben con amplio margen en cualquier GPU consumer.
- Despliegue: paquete Python `audivane-stems` (requiere Python 3.10 o superior), CLI `audivane-stems`, API Python `Separator` y `separate_file`, importación de carpeta en Audivane DSP 0.15 y demos en navegador. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia: 128 muestras (2,90 ms) en Small y Medium; 1.024 muestras (23,22 ms) en Quality. Los búferes de audio y el remuestreo añaden latencia adicional en modo en vivo.
- Cómputo por hop: 6,41 M MACs en Small, 14,93 M en Medium y 15,52 M en Quality.
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | SDR MUSDB18-HQ 4 stems (dB) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Audivane Stems Small | 978.303 | Hop 128 muestras; 0 hops lookahead | 4,652 | No disponible | Hugging Face, paquete Python, navegador |
| Audivane Stems Medium | 6.409.335 | Hop 128 muestras; 0 hops lookahead | 4,849 | No disponible | Hugging Face, paquete Python, navegador |
| Audivane Stems Quality | 6.409.463 | Hop 128 muestras; 7 hops lookahead | 5,109 | No disponible | Hugging Face, paquete Python, navegador |
| StemGenRT 0.7 | No disponible en la información | No disponible | 4,632 | No disponible | Igual que arriba |
| DeFormer-S (offline) | No disponible en la información | No disponible | 9,684 | No disponible | Igual que arriba |

Los valores de StemGenRT 0.7 y DeFormer-S proceden de la propia model card del autor y se usan como referencia, sin datos de licencia ni repositorio proporcionados.

## Limitaciones y advertencias

- La model card está truncada en la sección de limitaciones; solo se indica la limitación de formato de entrada (audio estéreo a 44,1 kHz en float32), sin más detalles disponibles.
- Licencia no especificada: no hay confirmación de permisos para uso comercial ni de condiciones de atribución, lo que supone un riesgo para producción.
- Alucinación y artefactos: no se documentan, pero la separación de stems con modelos de menos de 7 M de parámetros puede generar artefactos en mezclas densas o con instrumentos no presentes en el entrenamiento.
- Sesgos: los datos de entrenamiento (MUSDB18, MoisesDB, Mixing Secrets, MedleyDB, Slakh) pueden sobrerrepresentar ciertos géneros e instrumentos; no hay información sobre sesgos por género o estilo.
- Riesgo de fuga en evaluación: la model card indica que experimentos previos de selección de profesor y entrenamiento usaron material de test; además, 47 artistas del conjunto de desarrollo aparecen en entrenamiento y algunas referencias de biblioteca fueron generadas por un modelo profesor anterior, lo que puede inflar las métricas internas.
- Formato propietario: los pesos se publican como `weights.bin` con manifiesto `model.json` en float32, sin cuantizaciones oficiales ni formatos estándar; la verificación de integridad requiere `sha256sum -c SHA256SUMS`.
- Idiomas no aplicables, pero el modelo está orientado a música; conversación hablada, podcasts o habla no musical pueden quedar fuera de su dominio.
- Latencia en vivo: la latencia de 2,90 ms no incluye búferes de audio ni remuestreo, que pueden añadir tiempo significativo según la configuración.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Audivane/stems-v1
- Demo en navegador de Small: https://audivane.app/stems/try/
- Space comparativo: https://huggingface.co/spaces/Audivane/stems-demo
- Historial de ingeniería: https://audivane.app/research/stems-engineering/
- Código fuente y tests: https://github.com/audivane/stems
- Metodología de benchmarks: https://audivane.app/research/stems-benchmarks/#musdb50
- Comparativa de modelos y puntuaciones: https://audivane.app/research/stems-benchmarks/
