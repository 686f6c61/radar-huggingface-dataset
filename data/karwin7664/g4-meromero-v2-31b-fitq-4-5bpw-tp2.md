# karwin7664/G4-MeroMero-v2-31B-FITQ-4.5bpw-tp2

## Resumen

G4-MeroMero-v2-31B-FITQ-4.5bpw-tp2 es un checkpoint cuantizado del modelo zerofata/G4-MeroMero-v2-31B, publicado por el usuario karwin7664 en Hugging Face. El modelo base pertenece a la familia Gemma 4 (segun las etiquetas del repositorio) y cuenta con 31B parametros en su version original; esta variante aplica cuantizacion post-entrenamiento con el formato FITQ 1.0 (Fewest-Instruction Trellis Quantization) a 4,50 bits por peso, reduciendo el peso del repositorio a 19,94 GB.

La relevancia de esta ficha radica en su objetivo de despliegue: el checkpoint esta disenado para ejecutarse en configuraciones de 2 GPU de 16 GiB (32 GiB totales) con KV cache en q8 y una ventana de contexto de 128k, lo que lo hace adecuado para entornos de consumo o estaciones de trabajo modestas donde un modelo de 31B en precision completa no cabreria. El autor lo etiqueta como "portable" porque el formato FITQ es neutral respecto al hardware y funciona sin reconversion sobre CUDA sm_70 a sm_121a y Apple Metal, siempre que se use un motor compatible como CUDAXceed.

La model card atribuye la licencia Apache 2.0 del modelo base y proporciona verificacion de integridad mediante SHA-256 (`fitq verify PASS`). No se documentan datos sobre arquitectura interna, composicion del entrenamiento ni benchmarks, por lo que esas secciones se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (familia Gemma 4 segun etiquetas) |
| Parametros totales | 31B (nombre del modelo base) |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | 128k (configuracion objetivo de cuantizacion) |
| Tipos de cuantizacion | FITQ 1.0 trellis a 4,50 bpw; KV cache en q8 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (heredada del modelo base) |
| Formato de pesos | FITQ 1.0 (`.fitq`); tamano del repo 19,94 GB |

## Arquitectura y entrenamiento

La model card no ofrece detalles sobre la arquitectura interna del modelo base zerofata/G4-MeroMero-v2-31B, su proceso de entrenamiento, datos utilizados, ni si se aplicaron tecnicas como RLHF, DPO o decodificacion especulativa. Las etiquetas del repositorio indican que pertenece a la familia Gemma 4, pero no aportan informacion adicional sobre capas, atencion o sistema de entrenamiento. Tampoco se especifica si el modelo es denso o MoE, aunque el nombre y la ausencia de etiquetas MoE apuntan a un modelo denso; este dato no esta confirmado.

Lo unico documentado es el proceso de cuantizacion: la conversion se realizo automaticamente en la "EPYC2 FITQ Model Factory" con el cuantizador/verificador FITQ 1.0 (`fitq-Volta`), y el resultado se verifico con `fitq verify PASS`. La cuantizacion fue calibrada para un presupuesto de VRAM de 2 x 16 GiB (32 GiB total), contexto de 128k, KV en q8 y un perfil de calidad "fast". El formato `.fitq` es determinista y neutral respecto al hardware, por lo que el mismo fichero funciona en distintas arquias de GPU CUDA (sm_80, sm_86, sm_89, sm_90, sm_100, sm_120) y en Apple Metal sin reconversion especifica.

## Capacidades

- Generacion de texto y dialogos conversacionales segun el pipeline declarado `text-generation`.
- No se documentan capacidades especificas de razonamiento avanzado, matematicas, codigo, vision, audio o tool calling; el repositorio no las incluye.
- No se declara soporte de function calling ni uso en agentes.
- No se especifica soporte multilingue; el campo de idiomas aparece como no disponible.
- No consta ningun "thinking mode" ni etiquetas think en la model card.
- Compatible con motores de inferencia de la familia CUDAXceed (forkes por arquitectura: Volta, Turing, Ampere, Ada, Blackwell) y potencialmente con runtimes FITQ sobre Metal.

## Casos de uso

- Despliegue en estaciones de trabajo con 2 GPU de 16 GiB: el checkpoint de 19,94 GB encaja en 32 GiB totales con KV q8 y 128k de contexto, permitiendo servir un modelo de 31B en hardware de consumo o profesional moderado (por ejemplo, 2 x RTX 4080/4090 o 2 x A4000) que no admitirian el modelo en BF16.
- Asistente conversacional de contexto largo: la ventana de 128k permite mantener conversaciones multi-turno con documentos largos, sin recortar historial.
- Procesamiento de documentos extensos en memoria local: resumenes o extraccion de informacion de libros tecnicos o expedientes, dentro de un presupuesto de memoria controlado.
- Investigacion y evaluacion rapida de modelos cuantizados: el formato FITQ con verificacion SHA-256 expuesta permite reproducir experimentos de cuantizacion a 4,5 bpw y comparar calidad frente a otras cuantizaciones (GGUF, AWQ, etc.).
- Prototipos en entornos sin acceso a GPU de centro de datos: al ser neutral respecto al hardware (CUDA sm_70+ y Metal), puede desplegarse en una estacion con V100, RTX 30/40/50 o incluso en Apple Silicon via Metal si el runtime lo soporta.
- Inferencia local con motores CUDAXceed: al ser un checkpoint publicado junto con la toolchain de ese ecosistema, sirve de ejemplo funcional de integracion de FITQ en pipelines de inferencia personalizados.
- Uso como alternativa a un modelo de 31B en BF16 cuando el limite de VRAM es estricto: la reduccion a 4,5 bpw reduce el peso aproximadamente a la cuarta parte respecto a 16 bits, con un riesgo de degradacion de calidad que el usuario debe evaluar (no hay benchmarks publicados).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye evaluaciones de MMLU, HumanEval, GSM8K ni comparaciones de calidad frente al modelo base o a otras cuantizaciones. Solo indica que la cuantizacion se realizo con perfil `--quality fast`, sin cuantificar el impacto.

## Requisitos de hardware

- VRAM estimada para inferencia: presupuesto objetivo de 2 x 16 GiB (32 GiB totales) con KV cache q8 y contexto de 128k, segun la model card.
- Tamanos: repositorio de 19,94 GB para los pesos en FITQ 4,50 bpw; a esto se anade el KV cache (q8) y overhead del runtime.
- GPU recomendadas (segun el ecosistema documentado): arquitecturas CUDA sm_70 (V100, Titan V), sm_75 (T4, 2080 Ti, Quadro RTX 6000/8000), sm_80/86 (A100, RTX 30), sm_89 (RTX 40, L40S, RTX 6000 Ada), sm_90 (H100) y sm_120a/121a (RTX 50, RTX PRO 6000, DGX Spark). Compatible tambien con Apple Metal.
- Cabe en consumer GPU: si, en configuraciones de 2 GPU con al menos 16 GiB cada una (por ejemplo 2 x RTX 4080/4090) o en una sola GPU de 24-32 GiB si el contexto se reduce. No cabe en una GPU consumer de 8-12 GiB sin un contexto mucho menor.
- Opciones de despliegue: motores CUDAXceed (hub principal y forkes por arquitectura: AmpereXceed-Dense, VoltaXceed-Dense, TuringXceed-Dense, AdaXceed-Dense, BlackwellXceed-Dense, y los forkes completos VoltaXceed, TuringXceed, AmpereXceed, AdaXceed, BlackwellXceed); el formato FITQ no parece compatible de forma nativa con vLLM, llama.cpp, Ollama o TGI segun la informacion disponible, por lo que estos motores no deben asumirse sin verificacion.
- Latencia y throughput estimados: no disponibles. La model card menciona "native Tensor-Core speed" de forma generica sin cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion / formato | Licencia | Notas |
|---|---|---|---|---|---|
| G4-MeroMero-v2-31B-FITQ-4.5bpw-tp2 | 31B (base) | 128k | FITQ 1.0, 4,50 bpw | Apache 2.0 | Objetivo 2 x 16 GiB, KV q8 |
| zerofata/G4-MeroMero-v2-31B | 31B | no disponible | Modelo base sin cuantizar | Apache 2.0 | Referencia original; sin datos de peso en esta informacion |
| Otras cuantizaciones del mismo modelo base (GGUF, AWQ, GPTQ) | 31B | no disponible | Formatos estandar de la comunidad | Apache 2.0 | No se han documentado en esta informacion |

No se dispone de modelos comparables adicionales en la informacion proporcionada.

## Limitaciones y advertencias

- No hay benchmarks publicados: se desconoce la degradacion de calidad introducida por la cuantizacion a 4,5 bpw, especialmente en tareas sensibles como razonamiento matematico o generacion de codigo.
- El formato FITQ 1.0 no es un estandar ampliamente soportado: solo los motores del ecosistema CUDAXceed (y potencialmente Metal via FITQ) aparecen como compatibles. No asumir compatibilidad con llama.cpp, Ollama, vLLM o TGI sin verificar.
- El modelo es un derivado de terceros (conversion automatica en EPYC2 FITQ Model Factory): no hay informacion detallada sobre la calibracion ni sobre los datos utilizados por el autor original del modelo base.
- No se conocen detalles sobre sesgos, idiomas de entrenamiento ni seguridad; el campo de idiomas esta vacio.
- El aviso de licencia remite a la model card del modelo base (Apache 2.0); para uso comercial y redistribucion, revisar los terminos upstream completos, no solo la etiqueta del repo derivado.
- La model card incluye banners promocionales y enlaces externos (CUDAXceed, X, GitHub Sponsors); no son documentacion del modelo y deben tratarse con las precauciones habituales de contenido de terceros.
- El modelo tiene muy poca traccion (58 descargas, 0 likes) en el momento de la consulta; se recomienda validar su reproducibilidad y calidad antes de usarlo en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/karwin7664/G4-MeroMero-v2-31B-FITQ-4.5bpw-tp2
- Modelo base: https://huggingface.co/zerofata/G4-MeroMero-v2-31B
- Repositorio del hub CUDAXceed: https://github.com/wjsghk7664/CUDAXceed
- Simulador interactivo de configuracion GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- Cuenta en X: https://x.com/CudaXceed
- Patrocinio: https://github.com/sponsors/wjsghk7664
- Fork AmpereXceed-Dense: https://github.com/wjsghk7664/AmpereXceed-Dense
- Fork VoltaXceed-Dense: https://github.com/wjsghk7664/VoltaXceed-Dense
- Fork TuringXceed-Dense: https://github.com/wjsghk7664/TuringXceed-Dense
- Fork AdaXceed-Dense: https://github.com/wjsghk7664/AdaXceed-Dense
- Fork BlackwellXceed-Dense: https://github.com/wjsghk7664/BlackwellXceed-Dense
- Forks completos: https://github.com/wjsghk7664/VoltaXceed · https://github.com/wjsghk7664/TuringXceed · https://github.com/wjsghk7664/AmpereXceed · https://github.com/wjsghk7664/AdaXceed · https://github.com/wjsghk7664/BlackwellXceed
- Herramienta de cuantizacion/verificacion FITQ: https://github.com/wjsghk7664/fitq-Volta
- Especificacion FITQ 1.0: https://github.com/Morrowmake/fitq/blob/main/FORMAT.md
- Fichero de integridad SHA-256: SHA256SUMS.txt (dentro del repositorio de Hugging Face)
