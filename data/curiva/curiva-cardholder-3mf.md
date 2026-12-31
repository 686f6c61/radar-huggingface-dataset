# curiva/curiva-cardholder-3mf

## Resumen

CURIVA cardholder 3MF no es un modelo de inteligencia artificial sino un paquete de geometria 3D imprimible publicado por el usuario curiva en Hugging Face bajo el identificador `curiva/curiva-cardholder-3mf`. Se trata de una reproduccion parametrica, en malla real y con unidades en milimetros, de un render conceptual de un tarjetero de tarjetas de visita con tematica medica (casa, maletin, corazon con linea de ECG y estetoscopio). El paquete incluye dos ficheros 3MF (placa de impresion con las 12 piezas separadas y conjunto ensamblado) y tres imagenes de previsualizacion.

El modelo resuelve un problema de fabricacion digital: permite imprimir directamente una pieza decorativa y funcional sin necesidad de trazar el render original, con dimensiones definidas (205 × 90 × 96 mm), sin soportes y compatible con camas de 220 × 220 mm. Es relevante ahora para la comunidad de fabricacion aditiva porque el autor publica tanto la geometria final como el generador parametrico en Python (trimesh, manifold3d y shapely), lo que permite regenerar y modificar el diseno.

No dispone de arquitectura de red neuronal, parametros, contexto, cuantizacion ni idiomas: la ficha se cumplimenta con esos campos marcados como no disponibles y se documentan en su lugar las especificaciones de impresion, materiales y montaje aportadas por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (no es un modelo de IA; es un paquete de malla 3D generada con CSG y Python: trimesh, manifold3d, shapely) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no aplica) |
| Longitud de contexto | no disponible (no aplica) |
| Tipos de cuantizacion | no disponible (no aplica) |
| Idiomas soportados | no disponible (no aplica) |
| Licencia | other |
| Formato de pesos | 3MF (malla poligonal); imagenes PNG de previsualizacion; generador en Python (`build2.py`) |

Datos adicionales del paquete:

| Parametro | Valor |
|---|---|
| Dimensiones totales | 205 × 90 × 96 mm (ancho × fondo × alto) |
| Bolsillo para tarjetas | 93 × 61 mm interiores, suelo a 8 mm sobre la base |
| Alturas de paredes | 36 mm (frontal) y 72 mm (trasera) |
| Volumen solido | 537 cm³ |
| Peso estimado | 666 g en PLA al 100 % solido; 200–230 g con relleno del 15 % |
| Numero de piezas | 12 |
| Compatibilidad de cama | 220 × 220 mm en una sola pieza |
| Soportes | no requiere |
| Boquilla / capa | 0,4 mm / 0,2 mm, 3 paredes, 4 capas superior e inferior |
| Relleno recomendado | 10–15 % |
| Descargas / likes | 0 descargas, 1 like |
| Fecha de creacion / actualizacion | 2026-12-30 / 2026-12-30 |

## Arquitectura y entrenamiento

No aplica: no existe arquitectura de red neuronal ni proceso de entrenamiento. El objeto es una malla poligonal generada de forma parametrica mediante geometria constructiva de solidos (CSG) con Python, usando las librerias trimesh, manifold3d y shapely. Los parametros clave (tamano del zocalo, tamano de la bandeja, tamano del bolsillo, alturas de pared, ancho del logotipo) estan definidos en la parte superior del script `build2.py`, lo que permite regenerar la pieza con dimensiones modificadas.

El diseno se organiza en 12 piezas pensadas para imprimirse por separado y ensamblarse con pegamento (cianocrilato o epoxi de dos componentes): cuerpo (zocalo, bandeja portatarjetas, casa, logotipo en relieve y poste del corazon), tejado con chimenea, maletin medico con asa, corazon con linea de ECG en ranura de 1,2 mm, cruz del fronton, cuatro ventanas de 8 × 8 mm, cruz del maletin y dos piezas del estetoscopio (anillo y pieza toracica). El logotipo va en relieve 1,0 mm y es legible con boquilla de 0,4 mm.

## Capacidades

- Generacion de geometria 3D imprimible en formato 3MF, con dos variantes: placa de impresion con las 12 piezas separadas apoyadas en z=0 y conjunto ensamblado para visualizacion, renders o impresion multimaterial.
- Impresion sin soportes ni brim sobre placa PEI texturizada, con boquilla de 0,4 mm y capas de 0,2 mm.
- Impresion con extrusor unico mediante cambio de filamento por colores (crema, verde oscuro y oliva) y pegado posterior de las piezas.
- Impresion multimaterial (AMS/MMU) abriendo el fichero ensamblado y asignando un filamento por objeto.
- Regeneracion parametrica del modelo mediante el script `build2.py` para ajustar dimensiones.
- Documentacion de montaje paso a paso e instrucciones de acabado alternativo (imprimir todo en crema y pintar con acrilico, aprovechando las ranuras profundas).

## Casos de uso

- Impresion directa de un tarjetero de tarjetas de visita: el fichero `curiva_cardholder_printplate.3mf` contiene las 12 piezas ya colocadas en z=0 y cabe en cualquier cama de 220 × 220 mm, por lo que se puede lanzar la impresion sin preparar soportes ni recolocar piezas.
- Regalo corporativo o de marca para consultas medicas: el diseno incluye maletin, estetoscopio, corazon con ECG y cruz del fronton, con el logotipo en relieve de 1,0 mm, adecuado para personal sanitario.
- Fabricacion con extrusor unico: las piezas estan separadas por color y se ensamblan con pegamento, de modo que no se necesita AMS ni MMU; basta con cambiar de filamento crema a verde y a oliva.
- Impresion multimaterial: abriendo `curiva_cardholder_assembled.3mf` y asignando un filamento por objeto se obtiene la pieza acabada de una sola tirada en impresoras con sistema multimaterial.
- Rediseno y personalizacion: el generador `build2.py` permite modificar el tamano del bolsillo (93 × 61 mm por defecto), las alturas de pared (36 mm frontal y 72 mm trasera) o el ancho del logotipo para adaptar el tarjetero a otros formatos de tarjeta o marcas.
- Documentacion y renders de producto: el fichero ensamblado y las imagenes `preview_assembled.png`, `preview_front.png` y `preview_plate.png` sirven como material de catalogo antes de fabricar.
- Uso educativo en fabricacion aditiva: el flujo CSG con trimesh, manifold3d y shapely y las instrucciones de montaje con encajes de 0,4 mm son un ejemplo practico de diseno para ensamblaje sin soportes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Los unicos datos de rendimiento aportados por el autor son de fabricacion: volumen solido de 537 cm³, peso de 666 g en PLA al 100 % solido, 200–230 g estimados con relleno del 15 %, y configuracion de impresion de 0,4 mm de boquilla, capas de 0,2 mm, 3 paredes y 4 capas superior e inferior. No se indica tiempo de impresion ni consumo de material por pieza.

## Requisitos de hardware

- No aplica VRAM ni GPU: el artefacto no es un modelo de IA.
- Equipo de fabricacion: impresora FDM con boquilla de 0,4 mm y cama de al menos 220 × 220 mm para imprimir la pieza completa; el autor indica que no hacen falta soportes ni brim sobre placa PEI texturizada.
- Extrusor unico: suficiente, imprimiendo por colores y pegando las piezas.
- Sistema multimaterial (AMS/MMU): opcional, solo si se usa el fichero ensamblado con un filamento por objeto.
- Material: PLA (peso estimado de 200–230 g con relleno del 15 %); el autor menciona tambien la opcion de imprimir todo en crema y pintar con acrilico.
- Consumo de material: 537 cm³ de volumen solido y 666 g si se imprime al 100 %.
- Tiempo de impresion y throughput: no disponibles.
- Software: cualquier laminador compatible con 3MF; para regenerar la geometria, Python con trimesh, manifold3d y shapely.

## Comparativa con modelos similares

No disponible. No se han encontrado en la informacion proporcionada otros paquetes 3MF comparables de tarjeteros de tarjetas de visita, ni datos de descargas o valoraciones de alternativas que permitan una comparacion cuantitativa.

## Limitaciones y advertencias

- El paquete no es un modelo de lenguaje ni de vision: no tiene parametros, contexto, capacidades de generacion de texto ni soporte multilingue. Cualquier expectativa en ese sentido es incorrecta.
- La licencia figura como "other" sin texto de licencia incluido en la informacion disponible, por lo que no se puede confirmar si se permite el uso comercial, la redistribucion o la modificacion; conviene consultar la ficha original antes de reutilizarlo.
- Diferencias conocidas frente al render original: la geometria es CSG con aristas vivas en lugar de bordes redondeados organicos; no se incluye el simbolo circular "C" del logotipo (solo el texto), y el estetoscopio se simplifica a un anillo plano mas la pieza toracica apoyada en la base.
- El montaje requiere pegado con cianocrilato o epoxi de dos componentes; no es un diseno de encaje a presion sin adhesivo.
- Requiere cama de al menos 220 × 220 mm para imprimir el cuerpo completo en una pieza; no consta version troceada para camas menores.
- Los pesos son estimaciones del autor (666 g al 100 % y 200–230 g al 15 %); el consumo real dependera del laminador y del material.
- La impresion a dos o tres colores con extrusor unico implica cambios manuales de filamento y ensamblaje posterior, con riesgo de tolerancias en los encajes de 0,4 mm si la calibracion de la impresora no es precisa.
- No hay resultados de benchmarks, tiempos de impresion ni valoraciones de usuarios: 0 descargas y 1 like en el momento de la consulta.

## Enlaces

- Hugging Face: https://huggingface.co/curiva/curiva-cardholder-3mf
- Ficheros citados en la model card: `curiva_cardholder_printplate.3mf`, `curiva_cardholder_assembled.3mf`, `preview_assembled.png`, `preview_front.png`, `preview_plate.png`, `build2.py` (disponibles en el repositorio del enlace anterior)
- No se han encontrado en la busqueda otros enlaces (papers, blogs, repos, demos) asociados a este paquete.
