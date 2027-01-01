# bilgicoderteam/Mozaik-20M-Pilot-Base

## Resumen
Mozaik-20M Pilot (Base) v2 es un modelo de lenguaje de 24,12 millones de parámetros entrenado desde cero por bilgicoderteam. Su rasgo diferencial es que prescinde por completo del tokenizador: procesa el texto como bytes UTF-8 crudos mediante una arquitectura jerárquica en tres niveles (byte, unidad y bloque), lo que elimina los problemas derivados de los vocabularios fijos y permite cubrir cualquier cadena de texto sin tokens fuera de vocabulario.

Se trata de un modelo base bilingüe turco-inglés (aproximadamente 50/50) concebido como piloto de investigación: replica la arquitectura del futuro Mozaik-150M a menor anchura y profundidad para validar de extremo a extremo el pipeline de datos, entrenamiento, checkpoints e inferencia antes de la ejecución a gran escala. No es un asistente útil ni está ajustado para instrucciones o chat; su valor reside en demostrar que un transformador sin tokenizador puede entrenarse de forma estable y causal con un presupuesto de cómputo muy reducido.

Con 24.576 posiciones de contexto distribuidas en 1.024 bloques (unos 20.500 bytes de texto), una validación de 2,077 BPB y una licencia Apache 2.0, el modelo es relevante ahora como referencia reproducible para investigadores interesados en tokenización libre, modelos byte-level jerárquicos y arquitecturas eficientes en contexto largo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformador jerárquico byte-level sin tokenizador (encoder local byte/unidad, transformador global sobre bloques, decoder local) |
| Parametros totales | 24.120.704 (24,12 M), fp32 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 24.576 posiciones = 1.024 bloques (aproximadamente 20.500 bytes) |
| Tipos de cuantizacion | No disponible (pesos publicados en fp32; no se documentan cuantizaciones) |
| Idiomas soportados | Turco (tr) e inglés (en), aproximadamente 50 % / 50 % |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model.safetensors`) y PyTorch (`mozaik-20m-base.pt`) |

## Arquitectura y entrenamiento
El modelo sustituye el tokenizador por un encoder byte-level que comprime en dos etapas: 4 bytes se agrupan en 1 unidad y 6 unidades en 1 bloque. El transformador global opera sobre una secuencia de bloques unas 20 veces más corta que la del texto original, y un decoder local expande cada bloque de vuelta a unidades y a bytes de forma autorregresiva. Todo el cómputo es estrictamente causal: el modelo nunca ve los bytes que está prediciendo.

Los bloques emplean una regla "word-bounded": cada bloque ocupa una ranura de 24 posiciones que se cierra en el primer espacio, tabulador o salto de línea una vez acumula al menos 16 bytes (o cuando la ranura se llena), y el resto se rellena con padding. Esta regla solo consulta bytes ya observados, por lo que es causal, y el padding se reconstruye automáticamente durante la generación sin aparecer en la salida. El vocabulario de entrada es de 272 entradas (256 bytes más tokens especiales). La configuración por defecto es: anchuras byte/unidad/global de 192/320/512, 2+2 capas en encoder y decoder locales, 6 capas en el transformador global, 8 cabezas de consulta y 2 de clave/valor (GQA), RMSNorm, SwiGLU, QK-norm, RoPE (θ = 100.000), convoluciones depthwise causales en encoder y decoder (kernels 7 y 5), proyecciones de decoder específicas por posición, cabeza de salida sin atar y document masking para que los documentos empaquetados no se contaminen entre sí. La caché KV solo se mantiene a nivel de bloque, de modo que permanece pequeña incluso a fondo de contexto.

El piloto se entrenó 6.242 pasos sobre una mezcla de aproximadamente 2 GB (cada byte visto una sola vez), con un dataset compuesto por FineWeb2-HQ, BILGE-Wiki-Tr-Plus, finepdfs-edu, Havadis, ForumSohbetleri, OzenliDerlem, Wikisource, BILGE-Synthetic-Stories, BILGE-Synthetic-Math, Turkish-Recipe-Corpus, fineweb-edu, cosmopedia, Wikipedia, Project Gutenberg y finemath. No se documenta RLHF, DPO ni ajuste por instrucciones: es un modelo exclusivamente de preentrenamiento.

## Capacidades
- Generación de texto autorregresiva en turco e inglés, a partir de prefijos en bytes UTF-8.
- Modelado de lenguaje base: continuación coherente de documentos genéricos, sin seguimiento de instrucciones.
- Codificación libre de tokenizador: admite cualquier secuencia de bytes, incluidos alfabetos, símbolos y cadenas no cubiertas por vocabularios estándar.
- Contexto de hasta 24.576 posiciones (aproximadamente 20.500 bytes), adecuado para documentos largos en modelos de este tamaño.
- Causalidad estricta garantizada por diseño (document masking y regla de bloques causal).
- No se documentan capacidades de visón, audio, tool calling, function calling ni razonamiento en modo "thinking"; no es un modelo de chat.

## Casos de uso
- Investigación en tokenización libre: el modelo sirve de base para estudiar cómo afectan los esquemas byte-level jerárquicos a la perplejidad y a la transferencia entre idiomas, al compararlo contra modelos con BPE o SentencePiece del mismo tamaño.
- Validación de pipelines de datos bilingües: como los encoders byte-level consumen cada byte, puede emplearse para auditar la calidad de corpus turco-inglés intercalados y detectar problemas de normalización o de bytes corruptos sin depender del tokenizador.
- Generación de texto en entornos sin GPU: con 24 millones de parámetros en fp32 (alrededor de 0,4 GB en el repositorio) el modelo se ejecuta en CPU, lo que facilita prototipos educativos, demostraciones y pruebas de regresión en integración continua.
- Estudio de robustez multilingüe: la combinación turco-inglés cubre dos tipologías morfológicas muy distintas, útil para analizar morfología aglutinante en modelos byte-level.
- Referencia para escalado de arquitectura: los resultados del piloto ayudan a estimar el coste y el rendimiento esperados del Mozaik-150M antes de invertir en el entrenamiento completo.
- Benchmarking reproducible de contexto largo: su caché KV por bloques permite estudiar consumo de memoria y latencia con secuencias completas en entornos muy limitados.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La única métrica reportada es la validación de bits por byte (BPB): 2,077 global, con 2,158 en turco y 1,866 en inglés.

## Requisitos de hardware
- VRAM estimada: no disponible en la documentación; por tamaño (24,12 M en fp32, ~96 MB de pesos) cabe con holgura en cualquier GPU con al menos 1 GB de memoria, e incluso en CPU.
- GPU recomendadas: no se especifican; el modelo está pensado para ejecutarse en CPU y el uso de GPU es opcional.
- Cabida en GPU de consumo: sí, en cualquier tarjeta actual; incluso se ejecuta en CPU sin requisitos especiales.
- Opciones de despliegue: no es compatible con `transformers`, llama.cpp, vLLM ni Ollama; requiere el paquete `mozaik` desde GitHub (`pip install "mozaik[hf] @ git+https://github.com/nulyx/mozaik"`) y la función `mozaik.inference.Generator.load`.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares
No disponible: la información proporcionada no incluye benchmarks ni comparativas con modelos de la misma categoría (tokenizador libre, byte-level jerárquico o bilingüe turco-inglés de tamaño similar).

## Limitaciones y advertencias
- Es un artefacto de investigación, no un asistente: no está ajustado para instrucciones, chat ni seguimiento de comandos.
- Riesgos de alucinación y de generación incoherente en contextos largos, propias de un modelo base de 24 millones de parámetros con 6.242 pasos de entrenamiento.
- Sesgo de corpus: la mezcla de datos proviene de fuentes web y sintéticas bilingües (turco-inglés); los sesgos presentes en esas fuentes se trasladan al modelo.
- Cobertura lingüística restringida a turco e inglés; el rendimiento en otros idiomas no está documentado.
- Soporte de herramientas limitado: no es compatible con `transformers` y requiere el paquete `mozaik`; tampoco se documentan runtimes cuantizados ni despliegues en producción.
- La versión v1 (22,7 millones de parámetros, bloques fijos de 16 bytes) es incompatible con el código actual y no debe cargarse con la versión v0.8.35+; los ficheros v1 solo están en el historial del repositorio (revisión `2a16180`).
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución y avisos correspondientes; aun así, el modelo no es apto para producción sin ajuste posterior.

## Enlaces
- Hugging Face: https://huggingface.co/bilgicoderteam/Mozaik-20M-Pilot-Base
- Repositorio GitHub: https://github.com/nulyx/mozaik
- Release v2: https://github.com/nulyx/mozaik/releases/tag/mozaik-20m-v2
- Configuración de entrenamiento: https://github.com/nulyx/mozaik/blob/main/configs/pilot.toml
- Notas de diseño (turco): https://github.com/nulyx/mozaik/blob/main/docs/tasarim/mimari.md
- Revisión v1: https://huggingface.co/bilgicoderteam/Mozaik-20M-Pilot-Base/tree/2a16180d791af5186fbf8b3ecdf2e46b46168dd0
