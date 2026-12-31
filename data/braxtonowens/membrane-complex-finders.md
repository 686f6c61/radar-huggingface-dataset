# braxtonowens/membrane-complex-finders

## Resumen

`membrane-complex-finders` es un conjunto de tres redes neuronales convolucionales publicadas por braxtonowens (Owens, Hart, Morse & Jensen) que localizan complejos macromoleculares embebidos en membranas dentro de tomogramas de crio-microscopia electronica (cryo-ET). En concreto, detectan el motor flagelar bacteriano (`flagellar_motor`), la maquinaria del pilus tipo IV (`type_iv_pilus_machine`) y el sistema de secrecion tipo IV (`type_iv_secretion_system`).

A diferencia de una red de segmentacion, estas redes generan un mapa de centros: la prediccion alcanza su maximo en el centro de cada complejo, de modo que el picking se reduce a una busqueda de picos en lugar de a un analisis de componentes conexas. Las coordenadas resultantes estan listas para promediado de subtomogramas (subtomogram averaging).

El modelo es relevante porque resuelve un cuello de botella clasico del analisis de cryo-ET, el picking manual de particulas, en un rango de resolucion concreto (10-20 A/px) y con orientacion de membrana incluida, lo que permite obtener primas de tilt y psi para el promediado. Cada red tiene aproximadamente 8 M de parametros, por lo que su coste de inferencia es bajo y cabe en GPU de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | U-Net 2.5D (`ezm-2d-centre`), 5 slabs Z de 5 nm como canales |
| Parametros totales | ~8 M por red (tres redes independientes) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; ventana de 5 slabs Z (25 nm) con paso de 3 nm en Z |
| Tipos de cuantizacion | no disponible (pesos PyTorch sin cuantizacion documentada) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | BSD-3-Clause (pesos) |
| Formato de pesos | pesos de PyTorch gestionados por `torch-segment-tomogram` (repo de 0.1 GB) |

Otros datos: entrada reescalada a 10 A/px con estiramiento de percentiles 0.5/99.5; salida de un unico mapa de centros; inferencia por barrido en Z cada 3 nm.

## Arquitectura y entrenamiento

El modelo es una U-Net 2.5D (`ezm-2d-centre`) que recibe como canales cinco slabs Z de 5 nm centrados en -6, -3, 0, +3 y +6 nm del plano que se quiere predecir, y devuelve un unico mapa de centros. La red se aplica por barrido a lo largo del eje Z con un paso de 3 nm, lo que evita trabajar en 3D completo y mantiene el coste computacional en el orden de una imagen 2D. La arquitectura `EzmUNet` proviene de easymode (mgflast/easymode) a la mitad de la anchura de filtros, lo que da los ~8 M de parametros por red.

El entrenamiento uso 801 tomogramas con coordenadas anotadas por expertos, procedentes de la base de datos de tomogramas del laboratorio Jensen (TomoDB1 d1-d4) y del conjunto publico de motores flagelares de la universidad BYU publicado para la competicion Kaggle de 2025. Se entreno una red por tipo de maquinaria: 668 tomogramas para el motor flagelar, 107 para el pilus tipo IV y 31 para el T4SS. En cada caso, los sitios de los otros tipos presentes en esos tomogramas se trataron como fondo. No se documenta el uso de RLHF ni de tecnicas de ajuste por preferencias, algo esperable en un modelo de vision biomedica.

Adicionalmente, el paquete `torch-segment-tomogram` proporciona utilidades complementarias: `membrane_normals` estima la normal de membrana saliente y la planaridad en cada posicion, y `relion_euler_angles` convierte esa normal en primas de tilt y psi para RELION.

## Capacidades

- Deteccion de centros de complejos embebidos en membrana en tomogramas cryo-ET (mapa de centros en lugar de mascara de segmentacion).
- Tres clases especificas: motor flagelar bacteriano, maquinaria del pilus tipo IV y sistema de secrecion tipo IV.
- Salida de coordenadas listas para subtomogram averaging en RELION.
- Estimacion de orientacion local (`membrane_normals`) y conversion a angulos de Euler de RELION (`relion_euler_angles`).
- Inferencia 2.5D con barrido en Z y opcion de test-time augmentation (los autores reportan `tta` de 1 o 2 segun el modelo).
- Integracion con `torch-segment-tomogram`: descarga de pesos a una revision fijada con verificacion de sha256 por archivo.
- Descubrimiento de caracteristicas mediante `list_features()`, que lista las tres redes junto a las de easymode ya incluidas en el paquete.
- No soporta generacion de texto, razonamiento, codigo, tool calling ni agentes: es un modelo puramente de vision volumetrica especializada.

## Casos de uso

- Picking automatizado de motores flagelares en tomogramas bacterianos: se ejecuta `predict_probabilities(tomogram, pixel_spacing, "flagellar_motor")` y se buscan los picos del mapa de centros, sustituyendo el marcado manual de particulas en lotes de cientos de tomogramas.
- Promediado de subtomogramas en RELION: las coordenadas de los picos, junto con la normal de membrana estimada, generan primas de tilt y psi que aceleran la convergencia del refinamiento de estructuras de membrana.
- Analisis de maquinaria de secrecion en estudios de patogenesis: la red `type_iv_secretion_system` localiza T4SS en tomogramas de una especie bacteriana concreta, util para contar y distribuir complejos por celula.
- Cribado de pilus tipo IV en bibliotecas de tomogramas: con 158 de 171 sitios detectados (0,924) en el conjunto de prueba, es adecuado para generar candidatos iniciales que luego se verifican manualmente.
- Control de calidad en instalaciones de criomicroscopia: comprobar en tomogramas de prueba que la distribucion de picos es consistente con la biologia esperada antes de lanzar el promediado.
- Segmentacion asistida por membrana: combinar el mapa de centros con las utilidades de `membrane_normals` para obtener planos de membrana local y separar el interior celular del exterior.
- Integracion en pipelines de CI o scripts de reparo: el paquete fija una revision y verifica sha256, lo que permite cadenas reproducibles de procesado sobre repositorios de tomogramas.

## Benchmarks y rendimiento

Los autores reportan recuperacion sobre tomogramas bacterianos no vistos en entrenamiento, contando un sitio anotado por expertos como detectado si alguno de los 50 picos mas altos del tomograma cae a menos de 20 nm, usando `torch-segment-tomogram`:

| Caracteristica | Sitios encontrados | Tomogramas | TTA |
|---|---|---|---|
| `flagellar_motor` | 121 de 144 (0,840) | 97 | 1 |
| `type_iv_pilus_machine` | 158 de 171 (0,924) | 54 | 2 |
| `type_iv_secretion_system` | 33 de 40 (0,825) | 14 | 2 |

No se han publicado resultados de benchmarks en la informacion disponible para comparar con modelos similares (no hay MMLU, HumanEval ni metricas equivalentes, al no ser un modelo de lenguaje). Los propios autores advierten de que cada cifra corresponde a una red, una semilla y una unica evaluacion; el test de T4SS son 40 sitios en 14 tomogramas de una sola especie, por lo que la incertidumbre es amplia, y 25 de los tomogramas de test tienen copia en entrenamiento.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. Con ~8 M de parametros por red (decenas de MB en precision completa) y una U-Net 2D aplicada por slabs, el pico de memoria en inferencia es bajo y deberia caber en cualquier GPU de consumo moderna; la restriccion real es la RAM del sistema para cargar el tomograma completo.
- GPU recomendadas: no disponible. Por tamano, cualquier GPU con al menos 8 GB de VRAM es suficiente; A100, H100 o RTX 4090 no aportan ventaja significativa frente a tarjetas mas modestas.
- Cabe en GPU de consumo: si, previsiblemente en tarjetas como RTX 3060, RTX 4070 o superiores; no hay datos oficiales de requisitos minimos.
- Opciones de despliegue: libreria `torch-segment-tomogram` (Python y PyTorch) con descarga automatica de pesos desde Hugging Face, revision fijada y verificacion de sha256. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de modelos comparables en la informacion proporcionada. La referencia metodologica mas directa es easymode (`mgflast/easymode`), del que deriva la arquitectura `EzmUNet` a mitad de anchura de filtros y cuyas redes de proposito general ya se distribuyen en `torch-segment-tomogram`. Tampoco hay datos publicados en la ficha para comparar contra otras redes de picking de particulas en cryo-ET.

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `membrane-complex-finders` | ~8 M por red | 5 slabs Z de 5 nm, paso 3 nm | T4SS 0,825; pilus 0,924; motor 0,840 | BSD-3-Clause (pesos) | Hugging Face + `torch-segment-tomogram` |
| easymode (referencia) | no disponible | no disponible | no disponible | GPL-3.0 (arquitectura) | GitHub y paquete `torch-segment-tomogram` |
| Otros modelos de picking en cryo-ET | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Entrenado en cryo-ET bacteriano a aproximadamente 10-20 A/px y no ha sido probado fuera de ese rango de resolucion.
- El mapa de centros no es una segmentacion: no proporciona contorno ni mascara del complejo, solo su posicion y, opcionalmente, la normal de membrana.
- El modelo de T4SS se entreno con 31 tomogramas y se evaluo con 40 sitios en 14 tomogramas de una sola especie; la recall reportada (0,825) tiene una incertidumbre amplia y no esta garantizada su generalizacion a otras especies.
- Las cifras de rendimiento provienen de una unica semilla y una unica evaluacion por red.
- Veinticinco tomogramas del conjunto de prueba tienen copia en el conjunto de entrenamiento, lo que puede inflar las metricas reportadas.
- No hay datos de sesgos, alucinacion ni rendimiento multilingue porque el modelo no procesa texto.
- Licencia de pesos BSD-3-Clause. La arquitectura deriva de easymode, que es GPL-3.0; los pesos de easymode no se redistribuyen aqui, pero conviene revisar la compatibilidad de licencias si se integra en productos derivados.
- Repositorio creado el 2026-12-30 con 0 descargas y 0 likes: no hay evidencia de uso en produccion ni de mantenimiento continuado por parte de terceros.
- Requiere manejo de tomogramas que puede exigir bastante RAM del sistema; los requisitos exactos no estan documentados.
- No hay pipeline declarado en Hugging Face, por lo que el modelo no puede invocarse desde la Inference API del hub.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/braxtonowens/membrane-complex-finders
- Paquete y repositorio `torch-segment-tomogram`: https://github.com/teamtomo/teamtomo
- easymode (arquitectura base): https://github.com/mgflast/easymode
- Preprint de easymode: So-Last, Hale, Burt & Allegretti (2026), bioRxiv, https://doi.org/10.64898/2026.05.19.726344
- Cita del modelo: Owens, Hart, Morse & Jensen, manuscrito en preparacion (sin enlace disponible)
