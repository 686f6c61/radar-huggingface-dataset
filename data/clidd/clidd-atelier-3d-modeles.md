# CLIDD/clidd-atelier-3d-modeles

## Resumen

CLIDD/clidd-atelier-3d-modeles es un paquete de seis archivos GGUF publicados por CLIDD para ejecutar la cadena de generacion de 3D a partir de imagen del taller "Images et 3D" de Clidd Studio en una unica tarjeta grafica, junto a un modelo de conversacion. No es un modelo entrenado desde cero: son versiones cuantizadas de dos modelos libres existentes, microsoft/TRELLIS.2-4B (cinco archivos) y Qwen/Qwen3-4B (un archivo), sin reentrenamiento alguno.

Los cinco archivos derivados de TRELLIS.2-4B cubren las etapas del pipeline: colocacion del volumen en el espacio (`ss_flow.gguf`), generacion de forma a finesse 512 y 1024 (`shape_flow_512.gguf`, `shape_flow_1024.gguf`) y generacion de color a finesse 512 y 1024 (`tex_flow_512.gguf`, `tex_flow_1024.gguf`), todos en Q8_0 y de 1,38 GB cada uno. El sexto, `Qwen3-4B-q4_K.gguf` (2,26 GB), actua como lector de la peticion en texto para el modelo de dibujo, integrado como codificador de texto de FLUX.2 klein 4B, no como modelo conversacional.

La relevancia practica del repositorio es de despliegue: permite que un flujo image-to-3d de 4B caba en VRAM consumer mediante cuantizacion agresiva (solo 213 de 640 tensores pasan a Q8_0 en TRELLIS.2; en Qwen3-4B, los 253 tensores van a Q4_K) y se lea con herramientas ligeras como trellis.cpp y stable-diffusion.cpp. El repositorio ocupa 9,1 GB en total, con 4.022.468.096 parametros declarados en los metadatos del Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No especificada en la model card; deriva de microsoft/TRELLIS.2-4B (modelo de generacion 3D image-to-3D) y Qwen/Qwen3-4B (transformer decoder para texto) |
| Parametros totales | 4.022.468.096 (metadatos del Hub) |
| Parametros activos | No disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q8_0 (TRELLIS.2: 213 de 640 tensores cuantizados, el resto mantiene precision) y Q4_K (Qwen3-4B: 253 tensores) |
| Idiomas soportados | No disponible |
| Licencia | mit-et-apache-2.0: TRELLIS.2 bajo MIT (Microsoft Corporation) y Qwen3-4B bajo Apache 2.0 (Alibaba Cloud) |
| Formato de pesos | GGUF (6 archivos) |

| Archivo | Rol | Modelo de origen | Cuantizacion | Tamano |
|---|---|---|---|---|
| `ss_flow.gguf` | Colocacion del volumen en el espacio | TRELLIS.2 4B | Q8_0 | 1,38 GB |
| `shape_flow_512.gguf` | Forma, finesse 512 | TRELLIS.2 4B | Q8_0 | 1,38 GB |
| `shape_flow_1024.gguf` | Forma, finesse 1024 | TRELLIS.2 4B | Q8_0 | 1,38 GB |
| `tex_flow_512.gguf` | Color, finesse 512 | TRELLIS.2 4B | Q8_0 | 1,38 GB |
| `tex_flow_1024.gguf` | Color, finesse 1024 | TRELLIS.2 4B | Q8_0 | 1,38 GB |
| `Qwen3-4B-q4_K.gguf` | Lectura de la peticion en texto | Qwen3-4B | Q4_K | 2,26 GB |

## Arquitectura y entrenamiento

No hay informacion detallada de arquitectura ni de datos de entrenamiento en la model card. Los cinco archivos de TRELLIS.2 proceden de la conversion GGUF a 16 bits de ilintar/trellis2-gguf, sobre la que CLIDD aplico cuantizacion Q8_0 a 213 de las 640 matrices de tensores, dejando el resto en su precision original. El archivo de Qwen3-4B fue convertido mediante stable-diffusion.cpp, y sus 253 matrices se cuantizaron a Q4_K. Ninguno de los modelos ha sido reentrenado.

El repositorio no contiene el modelo completo: la cadena de ejecucion requiere archivos adicionales (DINOv3, decodificadores y recorte de fondo) publicados en ilintar/trellis2-gguf con sus propias licencias. La inferencia de los archivos TRELLIS.2 se realiza con trellis.cpp, y la del archivo Qwen3 con stable-diffusion.cpp.

## Capacidades

- Generacion de geometria 3D a partir de imagen (pipeline image-to-3d), en dos resoluciones de finesse: 512 y 1024.
- Control de la colocacion del volumen generado en el espacio mediante una etapa dedicada (`ss_flow.gguf`).
- Generacion de textura y color por separado de la generacion de forma.
- Interpretacion de una peticion en texto para guiar la generacion, a traves de Qwen3-4B como codificador de texto.
- Ejecucion combinada de la cadena 3D junto a un modelo de conversacion en la misma GPU, objetivo declarado del paquete.
- No se declara soporte de tool calling, funcion calling, modo think ni capacidades multimodales adicionales.
- Idiomas soportados: no disponible.

## Casos de uso

- Generacion de activos 3D para prototipado de videojuegos: procesar conceptos en imagen con las etapas `shape_flow_512.gguf` y `tex_flow_512.gguf` para obtener mallas texturizadas de 512 de finesse y revisar variantes rapidamente antes de pasar a 1024.
- Taller domestico de image-to-3d con tarjeta consumer: usar el paquete completo (5 archivos TRELLIS.2 en Q8_0 mas Qwen3-4B en Q4_K, en total unos 9,2 GB de pesos) para que la cadena quepa en una unica GPU junto a un modelo de conversacion.
- Catalogacion o escaparatismo digital: generar modelos 3D texturizados a partir de fotos de producto con las fases de forma y color separadas, lo que permite comprobar la geometria antes de gastar computo en textura.
- Prototipado de piezas para impresion 3D: emplear `ss_flow.gguf` y las fases de forma para producir volumenes orientados correctamente en el espacio y elegir entre 512 o 1024 de finesse segun detalle necesario.
- Documentacion tecnica de una cadena image-to-3d reproducible: el repo declara herramientas concretas (trellis.cpp y stable-diffusion.cpp), cuantizaciones exactas (213/640 tensores en Q8_0, 253 en Q4_K) y verificacion de huella por parte de Clidd Studio, lo que facilita integrar la cadena en un entorno controlado.
- Evaluacion comparativa de cuantizacion: usar `shape_flow_512.gguf` y `tex_flow_512.gguf` frente a sus versiones 1024 para medir impacto de finesse y cuantizacion en calidad de malla y tiempos de ejecucion.
- Despliegue de generador de texto integrado en un flujo de dibujo: emplear `Qwen3-4B-q4_K.gguf` como codificador de texto de FLUX.2 klein 4B en stable-diffusion.cpp, no como asistente conversacional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: los pesos suman aproximadamente 9,2 GB (cinco archivos de 1,38 GB mas uno de 2,26 GB), de modo que una inferencia con todos cargados de forma simultanea exige como minimo esa cifra en pesos mas margen de estado y decodificadores; no disponible el desglose por etapa.
- La carga secuencial por etapa (por ejemplo, solo forma o solo textura) reduce la VRAM pico a la de un archivo de 1,38 GB mas activaciones, aunque la model card no cuantifica ese pico.
- GPU recomendadas: no disponibles en la informacion proporcionada. El objetivo declarado del paquete es caber en una tarjeta grafica junto a un modelo de conversacion, sin nombrar modelos concretos.
- Cabe en GPU consumer: el diseno apunta a ello (cuantizacion Q8_0 selectiva y Q4_K), pero no se publican GPU verificadas ni apenas datos de prueba.
- Opciones de despliegue: trellis.cpp para los cinco archivos TRELLIS.2 y stable-diffusion.cpp para `Qwen3-4B-q4_K.gguf`. No se mencionan vLLM, llm-llama.cpp, Ollama ni TGI.
- Dependencias adicionales: archivos de DINOv3, decodificadores y recorte de fondo en ilintar/trellis2-gguf, con sus propias licencias.
- Latencia y throughput: no disponibles.
- Almacenamiento: el repositorio ocupa 9,1 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CLIDD/clidd-atelier-3d-modeles | 4.022.468.096 (metadatos Hub) | No disponible | GGUF (Q8_0, Q4_K) | mit-et-apache-2.0 | Hugging Face, 0 descargas, 0 likes |
| microsoft/TRELLIS.2-4B | No disponible | No disponible | No disponible | MIT | Modelo base original |
| ilintar/trellis2-gguf | No disponible | No disponible | GGUF 16 bits | No disponible | Origen de los cinco archivos TRELLIS.2 |
| Qwen/Qwen3-4B | 4B aprox. | No disponible | No disponible | Apache 2.0 | Modelo base del codificador de texto |

La posicion diferencial de este repositorio frente a ilintar/trellis2-gguf es la cuantizacion adicional: pasa 213 de 640 tensores a Q8_0 para reducir tamano, mientras que el paquete de ilintar se distribuye en 16 bits.

## Limitaciones y advertencias

- No es un modelo entrenado ni afinado: son conversiones cuantizadas de modelos existentes, segun declara la propia model card.
- `Qwen3-4B-q4_K.gguf` no esta pensado para conversacion; su papel es leer la peticion de texto para el modelo de dibujo dentro de stable-diffusion.cpp. Usarlo como asistente conversacional no es el proposito declarado y puede degradar resultados.
- Requiere archivos externos (DINOv3, decodificadores, recorte de fondo) con licencias propias para completar la cadena, no incluidos en este repositorio.
- Las herramientas indicadas son proyectos de inferencia con pocos datos publicados en esta ficha (trellis.cpp y stable-diffusion.cpp); no hay latencias ni tasas de exito verificadas.
- Repositorio sin descargas ni likes y publicado el 30 de diciembre de 2026: no existe validacion comunitaria en la informacion disponible.
- Riesgo de alucinacion, sesgos y limitaciones idiomaticas: no disponibles en la model card.
- Licencia: el paquete hereda MIT (TRELLIS.2) y Apache 2.0 (Qwen3-4B), ambas permisivas para uso comercial, pero la integracion con los archivos adicionales de ilintar/trellis2-gguf (DINOv3, decodificadores) debe verificarse por separado.
- El campo de licencia en el Hub figura como `other` con nombre `mit-et-apache-2.0`; el texto completo esta en el apartado "Licences" del enlace del repositorio, con archivos `LICENSE-TRELLIS.2.txt` y `LICENSE-Qwen3.txt`.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/CLIDD/clidd-atelier-3d-modeles
- Seccion de licencias del repositorio: https://huggingface.co/CLIDD/clidd-atelier-3d-modeles#licences
- Conversion GGUF de 16 bits de TRELLIS.2: https://huggingface.co/ilintar/trellis2-gguf
- Herramienta de inferencia de TRELLIS.2: https://github.com/pwilkin/trellis.cpp
- Herramienta de inferencia de Qwen3-4B GGUF: https://github.com/leejet/stable-diffusion.cpp
- Modelo base 3D: microsoft/TRELLIS.2-4B (referenciado en los metadatos del Hub)
- Modelo base de texto: https://huggingface.co/Qwen/Qwen3-4B
