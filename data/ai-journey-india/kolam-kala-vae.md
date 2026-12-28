# ai-journey-india/kolam-kala-vae

## Resumen

kolam-kala-vae es una VAE convolucional de 1,78 millones de parametros desarrollada por ai-journey-india (Raj Patil y Bhavesh Patil) que genera imagenes incondicionales de 64 x 64 pixeles de kolams, patrones geometricos de la tradicion artistica de Tamil Nadu, a partir de 32 numeros aleatorios con distribucion normal estandar. El modelo actua como baseline del proyecto Kolam Kala y es uno de los dos modelos de la demo publica del proyecto, junto a una DCGAN.

El modelo no se ha entrenado con kolams reales dibujados por artistas, sino con 18.000 imagenes sinteticas producidas por un generador propio por reglas (rejilla de 7 x 7 puntos, lineas en bucle tipo *sikku* y simetria de cuarto de giro). Su interes practico es servir como material didactico para entender el funcionamiento interno de una VAE y como referencia cuantitativa frente a una GAN del mismo dominio: declara un 60,7 % de muestras validas frente al 14,0 % de la DCGAN, con un KID x1000 de 4,6 frente a 188,1.

La relevancia actual es limitada fuera de su nicho: es un modelo pequeno, de un solo dominio, entrenado en una GPU de portatil de 4 GB en aproximadamente un minuto, pensado para aprendizaje y experimentacion con arte generativo y no para produccion. Se distribuye con licencia MIT en safetensors (encoder y decoder) y ONNX (solo decoder, pesos en 16 bits, 1,7 MB).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VAE convolucional (cuatro convoluciones hasta 4 x 4, espacio latente de 32 numeros, cuatro convoluciones transpuestas de vuelta) |
| Parametros totales | 1.776.065 (metadatos del Hub: 1.777.473); el decoder solo, 824.257 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo generativo de imagen, no secuencial; entrada de 32 valores latentes) |
| Tipos de cuantizacion | ONNX con pesos almacenados en 16 bits; no se documentan otras cuantizaciones |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (encoder y decoder) y ONNX (solo decoder, 1,7 MB) |
| Version del modelo | v0.1.0 |
| Entrada | 32 numeros aleatorios de una normal estandar |
| Salida | Una imagen en escala de grises de 64 x 64 pixeles, valores entre 0 (suelo) y 1 (harina de arroz) |
| Tamano del repositorio | 7,1 MB (0,0 GB en el Hub) |

## Arquitectura y entrenamiento

La arquitectura es una VAE clasica de tipo encoder-decoder. El encoder aplica cuatro operaciones de convolucion con reduccion espacial hasta mapas de 4 x 4 y proyecta el resultado en un espacio latente de 32 dimensiones; el decoder invierte el proceso mediante cuatro convoluciones transpuestas hasta recuperar la imagen de 64 x 64. Para generar imagenes solo se necesita el decoder (824.257 parametros), que es el componente exportado a ONNX para ejecucion en navegador.

El entrenamiento se realizo sobre 18.000 kolams generados por un programa de reglas propio (MIT), con 1.000 imagenes de validacion y 1.000 de test. Las muestras tienen rejilla de 7 x 7 puntos, lineas en bucle y simetria de cuarto de giro, sin duplicados ni por rotacion ni por reflexion. Se entreno en una unica RTX 3050 Ti de portatil con 4 GB de VRAM, en precision fp16, con batch de 256, optimizador AdamW y un ciclo unico de learning rate (pico de 2e-3), durante 40 epocas (aproximadamente un minuto). La funcion de perdida combina entropia cruzada binaria por pixel mas divergencia KL, con el peso completo de la KL activado tras diez epocas. No se documenta uso de RLHF, DPO ni tecnicas de alineacion.

## Capacidades

- Generacion incondicional de imagenes de kolams de 64 x 64 pixeles en escala de grises a partir de vectores latentes de 32 dimensiones.
- Muestreo controlado mediante el vector latente: distintos valores de entrada producen disenos distintos, lo que permite explorar el espacio latente.
- Simetria de cuarto de giro, lineas en bucle cerrado y puntos sobre rejilla en una parte de las muestras generadas (79,3 %, 76,3 % y 79,5 % respectivamente).
- Diversidad moderada: 607 muestras validas y diferentes de 1.000 frente a 25 de la DCGAN del proyecto.
- Inferencia en navegador mediante el decoder exportado a ONNX con pesos en 16 bits.
- No soporta tool calling, generacion de texto, razonamiento, codigo, matematicas, vision general ni agentes.
- No tiene capacidades multilingues ni modo de pensamiento: no es un modelo de lenguaje.

## Casos de uso

- Aprendizaje de VAE: el modelo permite inspeccionar encoder, decoder, espacio latente y perdida KL con un coste computacional minimo, ideal para cursos, talleres y notebooks de introduccion a modelos generativos.
- Generacion masiva de patrones para fondos y motivos decorativos: el decoder puede producir miles de disenos de 64 x 64 en muy poco tiempo, utiles como base para texturas o estampados que despues se reescalan y vectorizan.
- Demo interactiva en navegador: el ONNX del decoder (1,7 MB, pesos de 16 bits) se ejecuta en el cliente sin backend, facilitando demos educativas de arte generativo.
- Investigacion sobre evaluacion de modelos generativos: el conjunto de metricas del autor (validez por reglas, diversidad, memorizacion, KID) sirve como plantilla replicable para comparar VAE, GAN y modelos de difusion en dominios simbolicos.
- Prototipado de sistemas de diseno de patrones: como punto de partida rapido para experimentar con simetria y rejillas antes de escalar a un modelo mayor o a un dominio con datos reales.
- Comparacion controlada de arquitecturas: al existir una DCGAN gemela en el mismo repositorio y con los mismos datos, el par permite estudiar en practica las diferencias entre VAE y GAN en modo, cobertura y memorizacion.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre 1.000 muestras aleatorias sin filtro, evaluadas contra las reglas del generador):

| Metrica | Kolams reales de test | kolam-kala-vae | kolam-kala-dcgan |
|---|---|---|---|
| Validas (siguen todas las reglas) | 100 % | 60,7 % | 14,0 % |
| Simetricas tras un cuarto de giro | 100 % | 79,3 % | 15,2 % |
| Bucles cerrados, sin cabos sueltos | 100 % | 76,3 % | 94,4 % |
| Puntos sobre la rejilla | 100 % | 79,5 % | 95,1 % |
| Validas y diferentes, de 1.000 | 1.000 | 607 | 25 |
| Distancia media entre dos dibujos | 15,8 | 14,5 | 10,0 |
| Validas presentes en el set de entrenamiento (azar: 8,1 %) | 0 % | 6,1 % | 37,1 % |
| Distancia al kolam de entrenamiento mas cercano (nuevos: 4,7) | 4,7 | 5,4 | 4,9 |
| Validas, diferentes y nuevas, de 1.000 (nuevos: 918) | 1.000 | 570 | 20 |
| KID x 1000 (menor es mejor) | 0,0 | 4,6 | 188,1 |

Todos los valores del modelo son declarados por el autor y figuran como no verificados en el model-index.

## Requisitos de hardware

- VRAM estimada para inferencia: por debajo de 1 GB; el modelo completo pesa 7,1 MB y el decoder solo 824.257 parametros, por lo que incluso las cuantizaciones mas simples o el ONNX en FP16 ocupan menos de 2 MB.
- GPU recomendadas: ninguna en particular; el autor lo entreno en una RTX 3050 Ti de portatil con 4 GB.
- Cabe en cualquier GPU de consumo, en CPU y en navegador gracias al ONNX.
- Opciones de despliegue: PyTorch (safetensors) desde el repositorio del proyecto, ONNX Runtime (incluido Web/onnxruntime para navegador) para el decoder; no hay integracion documentada con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / dominio | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kolam-kala-vae | 1.776.065 | Kolams de 64 x 64, latente de 32 | 60,7 % validas; KID x1000 = 4,6 | MIT | Hugging Face, ONNX, PyTorch |
| kolam-kala-dcgan | no disponible | Mismo dominio y datos de entrenamiento | 14,0 % validas; KID x1000 = 188,1 | no disponible | Hugging Face |
| Otras VAE de imagenes sin condicionar | no disponible | Dominio generalista | no disponible | variable | variable |

La alternativa mas directa documentada es la DCGAN del mismo proyecto, que comparte datos y protocolo de evaluacion. No se han identificado otros modelos comparables sobre este dominio en la informacion disponible.

## Limitaciones y advertencias

- Alrededor del 39 % de las muestras incumplen alguna regla, con frecuencia una esquina a medio dibujar o un cruce que no coincide con los demas; al ser el espacio latente continuo y las decisiones de un kolam binarias, los puntos intermedios producen resultados intermedios.
- Cubre un unico tipo de kolam (rejilla 7 x 7, lineas en bucle tipo *sikku*, simetria de cuarto de giro); los kolams reales incluyen otras rejillas, formas libres, flores, aves y lamparas.
- "Valida" significa cumplir las reglas del generador sintetico, no ser bella ni ser reconocida como buen kolam por un artista; ningun artista ha valorado las imagenes.
- Resolucion fija de 64 x 64 pixeles en escala de grises; la demo amplia la imagen con suavizado de bordes.
- Entrenado solo con datos sinteticos: no ha visto kolams reales, lo que limita su fidelidad estilistica y la evaluacion de sus sesgos culturales.
- Riesgo de memorizacion bajo pero no nulo: un 6,1 % de las muestras validas aparecen en el set de entrenamiento, frente a un 8,1 % esperado por azar.
- Licencia MIT sin restricciones documentadas para uso comercial, pero el autor advierte explicitamente contra presentar las imagenes como kolams hechos a mano o como obra de un artista.
- No es un modelo de lenguaje: no procesa texto, no responde instrucciones y no tiene idiomas soportados.
- Los numeros de benchmarks son declarados por el autor y no estan verificados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ai-journey-india/kolam-kala-vae
- DCGAN del proyecto: https://huggingface.co/ai-journey-india/kolam-kala-dcgan
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/ai-journey-india/kolam-kala
- Repositorio del proyecto (carpeta 03-kolam-kala): https://github.com/bhaveshvinodpatil20/ai-journey/tree/main/03-kolam-kala
- Generador de kolams por reglas: https://github.com/bhaveshvinodpatil20/ai-journey/blob/main/03-kolam-kala/src/kolam_gen.py
- Notebook de evaluacion: https://github.com/bhaveshvinodpatil20/ai-journey/blob/main/03-kolam-kala/notebooks/03_evaluation.ipynb
- Perfil de Raj Patil: https://github.com/rajpatil1390
- Perfil de Bhavesh Patil: https://github.com/bhaveshvinodpatil20
- Version exacta para descarga: revision v0.1.0 del repositorio Hugging Face
