# Koushik-Katkam/kucet-frs-face-recognition

## Resumen

KUCET K2 FRS es una suite de modelos ONNX para reconocimiento facial y deteccion de ataques de presentacion (PAD), desarrollada por el Kakatiya University College of Engineering & Technology (KUCET) de Warangal, India. No es un modelo generativo ni un LLM: es un conjunto de extractores de caracteristicas especializados en biometria facial, orientado a sistemas de control de asistencia y verificacion de identidad en entornos de produccion.

La suite agrupa cuatro artefactos con roles diferenciados: SFace como reconocedor base, EdgeFace-Base como reconocedor de alta precision para dispositivos edge, GhostFaceNet como extractor de bajas FLOPs mediante cuellos de botella Ghost, y MiniFASNetV2 como detector de ataques de presentacion (deteccion de caras falsas o suplantaciones). Todos los reconocedores se entrenaron con perdida ArcFace (s=32.0, m=0.35) sobre alineamiento canonico de 5 puntos, y producen embeddings normalizados en la hiperesfera unidad (S^127 o S^511).

Su relevancia actual radica en el diseno para despliegue dual: GPUs Tesla T4 para servidor (FastAPI) y movil edge (Flutter), con artefactos ONNX autocontenidos sin ficheros sidecar. La model card declara conformidad estricta con la ley india de proteccion de datos personales (DPDP Act 2023), procesando imagenes en RAM de forma efimera y almacenando unicamente los vectores matematicos resultantes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN con perdida ArcFace (SFace, EdgeFace-Base, GhostFaceNet); clasificador de 2 clases con focal cross-entropy (MiniFASNetV2) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible (artefactos ONNX; se desconoce si se publican variantes INT8/FP16) |
| Idiomas soportados | en (etiqueta de idioma del repositorio; el modelo procesa imagenes, no texto) |
| Licencia | MIT |
| Formato de pesos | ONNX (ficheros unicos con parametros embebidos, sin sidecars `.onnx.data`) |

Especificaciones por submodelo:

| Submodelo | Rol | Entrada | Salida | Metrica / perdida | Umbral calibrado (tau) |
|---|---|---|---|---|---|
| SFace | Reconocedor base / fine-tuned | 112x112 RGB | 128-D en S^127 | ArcFace (s=32.0, m=0.35) | 0.482 |
| EdgeFace-Base | Reconocedor edge de alta precision | 112x112 RGB | 512-D en S^511 | ArcFace (s=32.0, m=0.35) | 0.464 |
| GhostFaceNet | Extractor de bajas FLOPs (Ghost bottleneck) | 112x112 RGB | 128-D en S^127 | ArcFace (s=32.0, m=0.35) | 0.433 |
| MiniFASNetV2 | Deteccion de ataques de presentacion (PAD) | 80x80 BGR | Logits de 2 clases | Focal cross-entropy | 0.500 |

## Arquitectura y entrenamiento

La suite combina tres arquitecturas de reconocimiento facial con perdida ArcFace, que entrena el clasificador sobre una variedad angular con margen aditivo (m=0.35) y escala (s=32.0), forzando separacion angular entre identidades en el espacio de embeddings. SFace y GhostFaceNet generan embeddings de 128 dimensiones; EdgeFace-Base genera 512 dimensiones. GhostFaceNet emplea cuellos de botella Ghost para reducir el coste computacional (FLOPs) manteniendo capacidad de representacion, lo que lo hace adecuado para inferencia en movil. MiniFASNetV2 es un clasificador binario independiente que opera sobre recortes de 80x80 en BGR y detecta ataques de presentacion (fotos impresas, pantallas, mascaras).

El entrenamiento se realizo con alineamiento canonico de 5 puntos segun el esquema ArcFace, lo que garantiza paridad geometrica entre los distintos reconocedores. La model card declara invariantes de verificacion: todos los embeddings de reconocimiento satisfacen norma L2 unitaria con desviacion maxima inferior a 1e-4, y todos los artefactos ONNX son de fichero unico. No se especifican en la informacion disponible el numero de tokens ni la composicion del dataset de entrenamiento (para modelos de vision, el equivalente seria el numero de identidades e imagenes), ni si hubo etapas de refinamiento adicionales.

## Capacidades

- Extraccion de embeddings faciales para verificacion 1:1 e identificacion 1:N.
- Tres reconocedores con distinto compromiso precision/coste: SFace (base), EdgeFace-Base (alta precision, 512-D) y GhostFaceNet (bajas FLOPs).
- Deteccion de ataques de presentacion mediante MiniFASNetV2, con umbral calibrado de 0.500 sobre logits.
- Embeddings normalizados en la hiperesfera unidad, aptos para similitud coseno directa.
- Artefactos ONNX autocontenidos, desplegables sin dependencias de ficheros externos.
- Orientado a biometria de asistencia y control de acceso (biometric-attendance).
- No soporta tool calling, agentes, razonamiento multi-paso ni generacion de texto: es un modelo de vision para feature extraction.

## Casos de uso

- Control de asistencia biometrico en entornos universitarios: el flujo captura la cara, ejecuta MiniFASNetV2 para descartar suplantaciones y extrae el embedding con SFace o EdgeFace-Base para comparar contra el registro autoritativo; los umbrales calibrados (0.482 y 0.464) permiten fijar la politica de aceptacion.
- Verificacion de identidad en acceso a recintos: EdgeFace-Base con embeddings de 512 dimensiones ofrece mayor separabilidad para decisiones 1:1 en puertas o tornos, con umbral de 0.464.
- Despliegue en movil (Flutter): GhostFaceNet, con cuellos de botella Ghost y embeddings de 128 dimensiones, reduce FLOPs y permite inferencia en dispositivo sin enviar imagenes al servidor.
- Servicio de reconocimiento en servidor con FastAPI sobre GPUs Tesla T4: la suite esta disenada explicitamente para el entorno `GPU T4 x 2`, lo que permite atender lotes de verificacion con los artefactos ONNX.
- Deteccion de fraude en sistemas de fichaje: MiniFASNetV2 se intercala antes del reconocedor para bloquear fotos impresas o pantallas, con umbral de logits de 0.500.
- Cumplimiento normativo en tratamiento biometrico: el diseno procesa la imagen en RAM de forma efimera y persiste solo los vectores en S^127/S^511, lo que facilita cumplir con minimizacion de datos bajo la DPDP Act 2023.
- Deduplicacion de registros biometricos: comparacion de embeddings 1:N contra el ledger de vectores para detectar identidades duplicadas en el alta de usuarios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; por el rol de los modelos (reconocedores faciales y PAD sobre entradas de 112x112 y 80x80), el consumo esperado es bajo, pero no se aportan cifras.
- GPU recomendadas: el autor declara como entorno objetivo dual Tesla T4 (`GPU T4 x 2`) para servidor.
- GPU de consumo: no se confirma compatibilidad con GPUs consumer en la informacion disponible.
- Despliegue: artefactos ONNX, lo que permite ejecucion con ONNX Runtime en servidor (FastAPI) y en movil via Flutter; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Embedding | Licencia | Disponibilidad |
|---|---|---|---|---|
| KUCET K2 FRS (SFace / EdgeFace-Base / GhostFaceNet) | Suite de reconocimiento facial + PAD en ONNX | 128-D y 512-D | MIT | Hugging Face (repo de 0.3 GB) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

No se dispone en la informacion proporcionada de datos de rendimiento ni de especificaciones de modelos alternativos que permitan una comparacion cuantitativa fiable.

## Limitaciones y advertencias

- No se han publicado benchmarks ni metricas de precision (por ejemplo, accuracy en LFW o similares); no es posible validar el rendimiento real antes de desplegar.
- El repositorio registra 0 descargas y 0 likes, y fue creado y actualizado en noviembre de 2026; se trata de un artefacto reciente y sin validacion comunitaria.
- Los umbrales calibrados (0.482, 0.464, 0.433, 0.500) son especificos de este entrenamiento; reutilizarlos con otros modelos o dominios de captura invalidaria la calibracion.
- El modelo esta etiquetado solo para ingles, aunque al operar sobre imagenes el sesgo linguistico no aplica; no se documenta el sesgo demografico del dataset de entrenamiento (edad, etnia, genero), un riesgo conocido en biometria facial.
- Riesgo de falsos positivos y negativos en la verificacion 1:N que crece con el tamano de la galeria; no se aportan curvas FAR/FRR.
- La conformidad con la DPDP Act 2023 es una declaracion del autor en la model card; no se aporta auditoria independiente.
- Licencia MIT: permite uso comercial, pero el tratamiento biometrico esta sujeto a normativa de proteccion de datos (RGPD en la UE, DPDP en India) que exige base legal, consentimiento y evaluacion de impacto, independientemente de la licencia del modelo.
- No se documentan variantes cuantizadas ni requisitos minimos de hardware para movil.

## Enlaces

- Hugging Face: https://huggingface.co/Koushik-Katkam/kucet-frs-face-recognition
