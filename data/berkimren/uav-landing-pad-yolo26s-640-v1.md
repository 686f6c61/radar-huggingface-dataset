# berkimren/uav-landing-pad-yolo26s-640-v1

## Resumen

`uav-landing-pad-yolo26s-640-v1` es un modelo de deteccion de objetos basado en Ultralytics YOLO26S, entrenado por el usuario berkimren para localizar pistas de aterrizaje de UAV (drones) y el logotipo central de la pista (clase `kios_logo`). El modelo parte de pesos preentrenados en COCO y se ajusta a 640 px durante hasta 100 epocas en una unica GPU, orientado a simulacion y robotica de aterrizaje autonomo.

El problema que resuelve es la deteccion fiable de la pista de aterrizaje y de su marca central en imagenes aereas, un paso previo a la fase de descenso y alineacion de un dron. Su relevancia radica en que ofrece un baseline ligero (variante S de la familia YOLO26) con metricas de validacion publicadas y un dataset abierto con DOI, lo que facilita reproducir y comparar experimentos en un dominio donde escasean los modelos públicos verificables.

Al tratarse de un modelo de deteccion de dos clases, no es un modelo de lenguaje ni multimodal generativo: no tiene ventana de contexto, capacidades conversacionales ni soporte multilingue. Su utilidad se limita a la inferencia de cajas delimitadoras sobre imagenes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ultralytics YOLO26S (detector de objetos de una etapa, familia YOLO) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos en formato PyTorch `.pt`) |
| Idiomas soportados | no disponible (modelo de vision; no aplica) |
| Licencia | AGPL-3.0 (pesos); dataset CC BY 4.0 |
| Formato de pesos | PyTorch (`best.pt`), cargable via `ultralytics` |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura YOLO26S de Ultralytics, un detector de objetos de una etapa con backbone y cabeza de prediccion densa. Se inicializa desde pesos preentrenados en COCO y se ajusta a resolucion de entrada de 640 px durante un maximo de 100 epocas en una sola GPU. La tarea es deteccion de cajas con dos clases: `landing_pad` (la pista) y `kios_logo` (el logotipo situado en el centro de la pista, denominado `kios` en el dataset original). No se documenta el uso de tecnicas como decodificacion especulativa, atencion lineal o RLHF/DPO, propias de modelos de lenguaje y no aplicables aqui.

El entrenamiento se realizo sobre el dataset `berkimren/uav-landing-pad-yolo` (CC BY 4.0, DOI 10.5281/zenodo.7477560), compuesto por 1.921 imagenes: 1.499 simuladas a 416x416 px y el resto de vuelos reales, con 2.324 cajas en total (1.655 de `landing_pad` y 669 de `kios_logo`). Las imagenes PNG se convirtieron a JPEG de alta calidad. El split mantiene juntos bloques de fotogramas consecutivos, con 1.382 / 260 / 279 imagenes para entrenamiento, validacion y prueba. El autor advierte que hay un unico diseno de pista y pocas escenas, por lo que los splits son muy parecidos entre si. El entrenamiento se ejecuto en la plataforma EVREN.

## Capacidades

- Deteccion de objetos en imagenes aereas con dos clases: `landing_pad` y `kios_logo`.
- Localizacion de la pista de aterrizaje y de su marca central para alimentar fases de descenso y alineacion de UAV.
- Inferencia sobre imagenes individuales a 640 px mediante la API de Ultralytics (`model.predict(..., imgsz=640)`).
- Integrable en pipelines de robotica y simulacion como modulo de percepcion visual.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues ni de generacion de texto.
- No dispone de modo thinking, vision generativa, audio ni otras modalidades.

## Casos de uso

- Aterrizaje autonomo de UAV en simulacion: el modelo detecta la pista y el logotipo central en cada fotograma para que el controlador ajuste la trayectoria de descenso; su resolucion de 640 px y su ligereza (variante S) permiten inferencia en tiempo real sobre hardware de a bordo modesto.
- Validacion de percepcion en banco de pruebas: sirve como baseline reproducible (metricas publicadas y dataset con DOI) para comparar nuevos detectores o tecnicas de aumento de datos en el mismo dominio.
- Seguimiento visual de pista en vuelos reales: al estar entrenado tambien con imagenes de vuelos reales, puede emplearse para localizar la pista en secuencias aereas y comprobar la robustez frente a condiciones reales.
- Deteccion de la marca central para alineacion fina: la clase `kios_logo` permite refinar el centrado del dron sobre la pista una vez detectada la region principal.
- Prototipado en robotica educativa o de investigacion: el codigo de uso con `huggingface_hub` y `ultralytics` es minimo, lo que facilita integrarlo en cuadernos y scripts de experimentacion.
- Etiquetado asistido y analisis de datasets: las detecciones pueden usarse para revisar anotaciones existentes o medir la calidad de nuevas imagenes antes de reentrenar.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados):

| Metrica | Valor |
|---|---|
| box mAP@50 | 0,93794 (93,8 %) |
| box mAP@50-95 | 0,68593 (68,6 %) |
| Precision | 98,6 % |
| Recall | 89,1 % |

Desglose por clase:

| Clase | AP@50 | Precision | Recall |
|---|---|---|---|
| landing_pad | 97,6 % | 97,8 % | 99,4 % |
| kios_logo | 90,0 % | 99,3 % | 78,9 % |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, al no ser aplicables a un detector de objetos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al ser un detector YOLO variante S a 640 px, el consumo es bajo y cabe en GPU de consumo, aunque el autor no publica cifras.
- GPU recomendadas: no disponible; el entrenamiento se realizo en una unica GPU en la plataforma EVREN sin especificar modelo.
- Cabe en GPU de consumo: si, previsiblemente en tarjetas tipo RTX 3060 o superiores, aunque no hay medicion publicada.
- Opciones de despliegue: libreria `ultralytics` (formato `.pt`); no se documentan exportaciones a ONNX, TensorRT, OpenVINO ni GGUF.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| uav-landing-pad-yolo26s-640-v1 | no disponible | no aplica | mAP@50 93,8 %; mAP@50-95 68,6 % | AGPL-3.0 | Hugging Face |
| Otros detectores YOLO de Ultralytics | no disponible | no aplica | no disponible en la informacion | AGPL-3.0 | Hugging Face / Ultralytics |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes en la informacion proporcionada para establecer una comparativa cuantitativa con modelos concretos de la misma categoria.

## Limitaciones y advertencias

- Sesgos conocidos: el dataset contiene un unico diseno de pista y pocas escenas, y los splits son muy parecidos entre si; el modelo puede degradarse ante pistas, iluminacion o fondos no representados.
- Riesgo de alucinacion: como detector, puede producir falsos positivos (cajas espurias) en escenas sin pista; el recall de `kios_logo` (78,9 %) es notablemente inferior al de `landing_pad`, por lo que la marca central puede perderse con frecuencia.
- Limitaciones de contexto o idioma: no aplica idioma; la limitacion principal es la variabilidad visual del dominio de entrenamiento.
- Restricciones de licencia: los pesos son AGPL-3.0 por haberse producido con Ultralytics YOLO; el uso comercial requiere una licencia Enterprise de Ultralytics. El dataset es CC BY 4.0 y exige citar a los autores del dataset.
- Caveats para produccion: las metricas declaradas no estan verificadas (`verified: false`); no hay datos publicados de VRAM, latencia ni throughput; el modelo tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion de la comunidad.
- Al ser un modelo de deteccion, no ofrece generacion de texto, razonamiento ni capacidades conversacionales.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/berkimren/uav-landing-pad-yolo26s-640-v1
- Dataset: https://huggingface.co/datasets/berkimren/uav-landing-pad-yolo
- DOI del dataset: https://doi.org/10.5281/zenodo.7477560
- Plataforma EVREN: https://evren.ssyz.org.tr/models/u9f8927a84422/iha-icin-inis-pisti-tespiti-kios-yolo26s
- Repositorio Ultralytics: https://github.com/ultralytics/ultralytics
