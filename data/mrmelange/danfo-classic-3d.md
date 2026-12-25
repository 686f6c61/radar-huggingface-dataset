# MrMelange/Danfo-Classic-3D

## Resumen

Danfo Classic 3D es un modelo de vehículo tridimensional de alta fidelidad que reproduce el clásico minibús amarillo de Lagos (Nigeria), también conocido como "danfo". Lo desarrolla Melange Studio y lo publica en Hugging Face bajo el usuario MrMelange. No se trata de un modelo de lenguaje ni de una red neuronal: es un conjunto de activos 3D en formatos Blender, FBX y GLB pensado para videojuegos, cine y renderizado arquitectónico.

El paquete se ofrece en dos variantes: una versión limpia y una versión "Lagos Street" con pegatinas, eslóganes pintados a mano, grafitis y óxido. Incluye interior completo (salpicadero con guantera practicable, radio y reproductor de casetes, ventilador de pinza, paño con flecos y bandeja de efectivo), 84 partes móviles con sus propios pivotes y una animación de demostración, escalado a dimensiones reales de 4,42 m de largo, 2,22 m de ancho con retrovisores y 1,97 m de alto.

Su relevancia radica en que cubre un vacío concreto: el autor indica que, al empezar su proyecto, no encontró ningún danfo de Lagos clásico adecuado y decidió modelarlo y liberarlo. La publicación es reciente (25 de diciembre de 2026), sin descargas ni "likes" registrados en el momento de redactar esta ficha, y el repositorio ocupa unos 0,1 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica; activo 3D poligonal (malla de triángulos) |
| Parametros totales | No disponible (no es un modelo neuronal) |
| Parametros activos | No aplica |
| Longitud de contexto | No aplica |
| Tipos de cuantizacion | No aplica |
| Idiomas soportados | No disponible |
| Licencia | CC BY 4.0 |
| Formato de pesos | BLEND (Blender 5.3), FBX y GLB |

Datos adicionales del activo:

| Parametro | Valor |
|---|---|
| Geometria (version limpia) | 815.951 triangulos |
| Geometria (version Lagos Street) | 942.968 triangulos |
| Partes moviles | 84, con pivotes propios |
| Escala real | 4,42 m x 2,22 m x 1,97 m |
| Texturas | Color plano de material; unica imagen: pantalla del mapa (1280 x 768) |
| Mapeado UV | La mayoria de piezas no tiene mapa UV |
| Tamano del repositorio | 0,1 GB |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

No existe arquitectura de red neuronal ni proceso de entrenamiento en el sentido habitual: el activo es una malla 3D creada en Blender 5.3, según la model card, "con asistencia de IA" y dirigida por Melange Studio. El diseño es original, inspirado en los minibuses amarillos de Lagos, y no una réplica con licencia de un vehículo real concreto.

La pieza destaca por su nivel de detalle mecánico: 84 partes independientes con pivotes (puertas delanteras, puertas laterales correderas, tapa del motor, dirección, pedales, palanca de cambios, ruedas y suspensión, limpiaparabrisas, relojes, manivelas de ventanilla, cinturones y adornos colgantes) más una animación de demostración. El modelo se probó únicamente en Blender 5.3, por lo que en otros programas será necesario ajustar materiales, pivotes y orientación de ejes.

## Capacidades

- Vehículo 3D completo con exterior e interior modelados, en dos variantes de acabado (limpia y Lagos Street).
- Rigidización parcial mediante 84 partes móviles con pivotes, entre ellas puertas, tapa del motor, dirección, pedales, palanca, ruedas, suspensión, limpiaparabrisas, relojes y manivelas.
- Animación de demostración incluida en los archivos de Blender.
- Salpicadero funcional: guantera practicable, radio y reproductor de casetes, ventilador de pinza, paño con flecos y bandeja de efectivo.
- Exportación a GLB y FBX para motores de juego y herramientas de tiempo real; BLEND para flujo de trabajo en Blender.
- Escalado a dimensiones reales, listo para encajar en escenas a escala métrica.
- No incluye capacidades de lenguaje, visión por computador, tool calling, agentes ni decodificación especulativa; no procede.

## Casos de uso

- Videojuego de conducción urbana ambientado en África Occidental: el vehículo encaja directamente como tráfico o vehículo jugable en escenas de carretera, con las puertas y la tapa del motor animables desde el motor del juego mediante los pivotes ya definidos.
- Complemento de escenario para un juego de gestión de transporte: la versión Lagos Street con pegatinas, eslóganes y óxido aporta variedad visual sin tener que crear variantes desde cero.
- Renderizado de arquitectura y visualización urbana: las dimensiones reales (4,42 m de largo, 2,22 m de ancho) permiten insertarlo en maquetas a escala métrica con proporciones correctas.
- Cortometraje o animación de producción independiente: la licencia CC BY 4.0 permite uso comercial con atribución, y el interior completo con salpicadero permite planos cortos dentro de la cabina.
- Maqueta impresa en 3D o visualización en realidad aumentada: el GLB puede integrarse en visores web y AR, aunque las cifras de 815.951 y 942.968 triángulos obligan a decimar antes de su uso en tiempo real en dispositivos móviles.
- Escena de exhibición o museo virtual sobre transporte público nigeriano: el paquete sirve como pieza de referencia cultural, con la atribución correspondiente al autor.
- Base para modding o rediseño: el archivo Blender con partes separadas permite sustituir el esquema de pintura, el interior o los letreros para crear variantes propias.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Al no tratarse de un modelo neuronal, no existen métricas de MMLU, HumanEval, GSM8K ni equivalentes. La model card solo aporta métricas geométricas: 815.951 triángulos en la versión limpia y 942.968 en la versión Lagos Street, con una única textura de 1280 x 768 (pantalla del mapa).

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica (no es un modelo de red neuronal); el consumo depende de la aplicación 3D que lo cargue.
- Carga en Blender: las dos variantes rozan el millón de triángulos, lo que exige memoria de tarjeta gráfica moderada-alta para edición fluida; una GPU con 4 GB de VRAM debería manejarlo en el archivo de origen, aunque las cifras no están publicadas por el autor.
- Uso en tiempo real: con ~0,8-0,9 millones de triángulos, el modelo no es una versión ligera de juego; será necesario aplicar decimación por niveles de detalle (LOD) para integrarlo en motores como Unity, Unreal o Godot.
- Opciones de despliegue: Blender 5.3 (probado por el autor), importadores de FBX y GLB de cualquier motor o herramienta 3D (Unreal, Unity, Godot, Three.js, visores web glTF), y visores de AR compatibles con GLB.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No hay otros activos comparables documentados en la información proporcionada; el autor señala explícitamente que no encontró un danfo de Lagos clásico disponible cuando empezó su proyecto. Como referencia genérica de categoría, los modelos de vehículos 3D para juegos suelen publicarse en tiendas de activos en el rango de decenas de miles de triángulos, mientras que este paquete va de 815.951 a 942.968 triángulos, lo que lo sitúa en la categoría de alta fidelidad. No se ofrecen cifras concretas de modelos alternativos.

| Criterio | Danfo Classic 3D | Alternativas comparables |
|---|---|---|
| Categoria | Vehiculo 3D de alta fidelidad (danfo de Lagos) | No disponible |
| Geometria | 815.951-942.968 triangulos | No disponible |
| Partes moviles | 84 con pivotes | No disponible |
| Formatos | BLEND, FBX, GLB | No disponible |
| Licencia | CC BY 4.0 (uso comercial con atribucion) | No disponible |
| Descargas en HF | 0 | No disponible |

## Limitaciones y advertencias

- No es una versión ligera para juegos: entre 815.951 y 942.968 triángulos hacen inviable su uso directo en tiempo real sin decimación y generación de LOD.
- Materiales simples: la model card indica que se usan colores planos de material y que la única imagen textura es la pantalla del mapa (1280 x 768); la mayor parte de las piezas carece de mapa UV, por lo que añadir texturizado PBR exigirá trabajo previo de desplegado.
- Compatibilidad: solo se ha probado en Blender 5.3. En otros programas hay que prever ajustes de escala, ejes, pivotes y materiales.
- Licencia: CC BY 4.0 permite uso personal y comercial, pero obliga a atribuir con el texto "Danfo Classic by Melange Studio"; omitir la atribución incumple la licencia.
- Origen asistido por IA: la model card declara que el modelo se hizo en Blender con asistencia de IA, lo que puede ser relevante para políticas internas de cadena de custodia en estudios.
- Estado del repositorio: recién publicado, con 0 descargas y 0 "likes"; no hay evidencia comunitaria de que el archivo se importe correctamente en motores concretos.
- Idiomas y localización: no disponible; el activo no tiene contenido textual más allá de los eslóganes pintados en la versión Lagos Street.
- Al tratarse de un activo 3D y no de un modelo de lenguaje, no procede hablar de sesgos, alucinación o límites de ventana de contexto.

## Enlaces

- Hugging Face: https://huggingface.co/MrMelange/Danfo-Classic-3D
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
- Sitio del estudio: https://melangestudio.netlify.app/
- Imagen frontal: https://huggingface.co/MrMelange/Danfo-Classic-3D/resolve/main/1%20Front%20corner.jpg
- Imagen trasera: https://huggingface.co/MrMelange/Danfo-Classic-3D/resolve/main/2%20Rear%20corner.jpg
- Imagen del salpicadero: https://huggingface.co/MrMelange/Danfo-Classic-3D/resolve/main/3%20Dash.jpg
- Puertas laterales abiertas: https://huggingface.co/MrMelange/Danfo-Classic-3D/resolve/main/4%20Side%20doors%20open.jpg
- Tapa del motor abierta: https://huggingface.co/MrMelange/Danfo-Classic-3D/resolve/main/5%20Engine%20lid%20open.jpg
- Lagos Street, frontal: https://huggingface.co/MrMelange/Danfo-Classic-3D/resolve/main/6%20Lagos%20Street%20front.jpg
- Lagos Street, trasera: https://huggingface.co/MrMelange/Danfo-Classic-3D/resolve/main/7%20Lagos%20Street%20rear.jpg
- Video de demostracion (puertas y guantera): https://huggingface.co/MrMelange/Danfo-Classic-3D/resolve/main/Doors%20and%20glove%20box.mp4
